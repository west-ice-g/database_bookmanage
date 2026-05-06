<template>
  <el-card>
    <template #header>借书登记</template>
    <el-form :model="form" ref="formRef" label-width="100px" style="max-width: 400px">
      <el-form-item label="读者ID" prop="reader_id">
        <el-input-number v-model="form.reader_id" :min="1" />
      </el-form-item>
      <el-form-item label="图书ID" prop="book_id">
        <el-input-number v-model="form.book_id" :min="1" />
      </el-form-item>
      <el-form-item>
        <el-button type="primary" @click="handleBorrow" :loading="loading">确认借书</el-button>
      </el-form-item>
    </el-form>
    <el-divider />
    <div style="color: #909399; font-size: 13px">
      提示：请先在"读者管理"中添加读者，在"图书管理"中添加图书，然后在此登记借阅。
    </div>
  </el-card>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { ElMessage } from 'element-plus'
import { borrowBook } from '../../api/borrow'

const formRef = ref(null)
const loading = ref(false)
const form = reactive({ reader_id: null, book_id: null })

async function handleBorrow() {
  if (!form.reader_id || !form.book_id) {
    ElMessage.warning('请输入读者ID和图书ID')
    return
  }
  loading.value = true
  try {
    await borrowBook(form)
    ElMessage.success('借阅成功')
    form.reader_id = null
    form.book_id = null
  } finally {
    loading.value = false
  }
}
</script>
