<template>
  <el-card>
    <template #header>借书登记</template>
    <el-form :model="form" ref="formRef" label-width="100px" style="max-width: 500px">
      <el-form-item label="读者" prop="reader_id" :rules="[{ required: true, message: '请选择读者' }]">
        <el-select
          v-model="form.reader_id"
          filterable
          remote
          reserve-keyword
          placeholder="输入借书证号或姓名搜索"
          :remote-method="searchReaders"
          :loading="readerLoading"
          clearable
          style="width: 100%"
        >
          <el-option
            v-for="r in readerOptions"
            :key="r.id"
            :label="`${r.card_no} - ${r.name}`"
            :value="r.id"
          />
        </el-select>
      </el-form-item>
      <el-form-item label="图书" prop="book_id" :rules="[{ required: true, message: '请选择图书' }]">
        <el-select
          v-model="form.book_id"
          filterable
          remote
          reserve-keyword
          placeholder="输入书名或ISBN搜索"
          :remote-method="searchBooks"
          :loading="bookLoading"
          clearable
          style="width: 100%"
        >
          <el-option
            v-for="b in bookOptions"
            :key="b.id"
            :label="`${b.title} (库存: ${b.stock})`"
            :value="b.id"
          />
        </el-select>
      </el-form-item>
      <el-form-item>
        <el-button type="primary" @click="handleBorrow" :loading="loading">确认借书</el-button>
      </el-form-item>
    </el-form>
  </el-card>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { ElMessage } from 'element-plus'
import { borrowBook } from '../../api/borrow'
import { getReaders } from '../../api/reader'
import { getBooks } from '../../api/book'

const formRef = ref(null)
const loading = ref(false)
const readerLoading = ref(false)
const bookLoading = ref(false)
const readerOptions = ref([])
const bookOptions = ref([])
const form = reactive({ reader_id: null, book_id: null })

async function searchReaders(keyword) {
  if (!keyword) { readerOptions.value = []; return }
  readerLoading.value = true
  try {
    const res = await getReaders({ keyword, status: 1 })
    readerOptions.value = res.data
  } finally {
    readerLoading.value = false
  }
}

async function searchBooks(keyword) {
  if (!keyword) { bookOptions.value = []; return }
  bookLoading.value = true
  try {
    const res = await getBooks({ keyword })
    bookOptions.value = res.data.filter(b => b.stock > 0)
  } finally {
    bookLoading.value = false
  }
}

async function handleBorrow() {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return
  loading.value = true
  try {
    await borrowBook(form)
    ElMessage.success('借阅成功')
    form.reader_id = null
    form.book_id = null
    formRef.value.resetFields()
  } finally {
    loading.value = false
  }
}
</script>
