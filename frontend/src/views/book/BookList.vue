<template>
  <el-card>
    <template #header>
      <div class="card-header">
        <span>图书管理</span>
        <el-button type="primary" @click="openDialog()">新增图书</el-button>
      </div>
    </template>
    <el-input v-model="keyword" placeholder="搜索书名/作者/ISBN" clearable style="width: 280px; margin-bottom: 16px" @input="fetchData" />
    <el-table :data="list" stripe v-loading="loading">
      <el-table-column prop="id" label="ID" width="60" />
      <el-table-column prop="isbn" label="ISBN" width="150" />
      <el-table-column prop="title" label="书名" min-width="180" />
      <el-table-column prop="author" label="作者" width="120" />
      <el-table-column prop="publisher" label="出版社" width="150" />
      <el-table-column prop="category_name" label="分类" width="100" />
      <el-table-column prop="stock" label="库存" width="60" />
      <el-table-column prop="total" label="总量" width="60" />
      <el-table-column label="操作" width="140">
        <template #default="{ row }">
          <el-button size="small" @click="openDialog(row)">编辑</el-button>
          <el-button size="small" type="danger" @click="handleDelete(row.id)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>
  </el-card>

  <el-dialog :title="isEdit ? '编辑图书' : '新增图书'" v-model="dialogVisible" width="520px">
    <el-form :model="form" :rules="rules" ref="formRef" label-width="100px">
      <el-form-item label="ISBN" prop="isbn">
        <el-input v-model="form.isbn" :disabled="isEdit" />
      </el-form-item>
      <el-form-item label="书名" prop="title">
        <el-input v-model="form.title" />
      </el-form-item>
      <el-form-item label="作者" prop="author">
        <el-input v-model="form.author" />
      </el-form-item>
      <el-form-item label="出版社">
        <el-input v-model="form.publisher" />
      </el-form-item>
      <el-form-item label="分类">
        <el-input v-model="form.category_id" placeholder="分类ID" />
      </el-form-item>
      <el-form-item label="库存" prop="stock">
        <el-input-number v-model="form.stock" :min="0" />
      </el-form-item>
      <el-form-item label="总量" prop="total">
        <el-input-number v-model="form.total" :min="0" />
      </el-form-item>
      <el-form-item label="位置">
        <el-input v-model="form.location" />
      </el-form-item>
    </el-form>
    <template #footer>
      <el-button @click="dialogVisible = false">取消</el-button>
      <el-button type="primary" @click="handleSave">保存</el-button>
    </template>
  </el-dialog>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getBooks, createBook, updateBook, deleteBook } from '../../api/book'

const list = ref([])
const loading = ref(false)
const keyword = ref('')
const dialogVisible = ref(false)
const isEdit = ref(false)
const formRef = ref(null)
const form = reactive({
  id: null, isbn: '', title: '', author: '', publisher: '',
  category_id: null, stock: 0, total: 0, location: '',
})
const rules = {
  isbn: [{ required: true, message: '请输入ISBN', trigger: 'blur' }],
  title: [{ required: true, message: '请输入书名', trigger: 'blur' }],
  author: [{ required: true, message: '请输入作者', trigger: 'blur' }],
}

onMounted(fetchData)

async function fetchData() {
  loading.value = true
  try {
    const res = await getBooks({ keyword: keyword.value })
    list.value = res.data || []
  } finally {
    loading.value = false
  }
}

function openDialog(row) {
  if (row) {
    isEdit.value = true
    Object.assign(form, row)
  } else {
    isEdit.value = false
    Object.assign(form, {
      id: null, isbn: '', title: '', author: '', publisher: '',
      category_id: null, stock: 0, total: 0, location: '',
    })
  }
  dialogVisible.value = true
}

async function handleSave() {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return
  const data = { ...form }
  delete data.id
  if (isEdit.value) {
    await updateBook(form.id, data)
  } else {
    await createBook(data)
  }
  ElMessage.success(isEdit.value ? '更新成功' : '新增成功')
  dialogVisible.value = false
  fetchData()
}

async function handleDelete(id) {
  await ElMessageBox.confirm('确定删除该图书？', '提示', { type: 'warning' })
  await deleteBook(id)
  ElMessage.success('已删除')
  fetchData()
}
</script>

<style scoped>
.card-header { display: flex; justify-content: space-between; align-items: center; }
</style>
