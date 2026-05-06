<template>
  <el-card>
    <template #header>
      <div class="card-header">
        <span>读者管理</span>
        <el-button type="primary" @click="openDialog()">新增读者</el-button>
      </div>
    </template>
    <el-input v-model="keyword" placeholder="搜索姓名/卡号" clearable style="width: 240px; margin-bottom: 16px" @input="fetchData" />
    <el-table :data="list" stripe v-loading="loading">
      <el-table-column prop="id" label="ID" width="60" />
      <el-table-column prop="name" label="姓名" width="100" />
      <el-table-column prop="card_no" label="借书证号" width="140" />
      <el-table-column prop="reader_type" label="类型" width="80">
        <template #default="{ row }">{{ row.reader_type === 'student' ? '学生' : '教师' }}</template>
      </el-table-column>
      <el-table-column prop="max_borrow" label="最大借阅" width="80" />
      <el-table-column prop="phone" label="电话" width="130" />
      <el-table-column prop="email" label="邮箱" />
      <el-table-column label="操作" width="140">
        <template #default="{ row }">
          <el-button size="small" @click="openDialog(row)">编辑</el-button>
          <el-button size="small" type="danger" @click="handleDelete(row.id)">停用</el-button>
        </template>
      </el-table-column>
    </el-table>
  </el-card>

  <el-dialog :title="isEdit ? '编辑读者' : '新增读者'" v-model="dialogVisible" width="500px">
    <el-form :model="form" :rules="rules" ref="formRef" label-width="100px">
      <el-form-item label="姓名" prop="name">
        <el-input v-model="form.name" />
      </el-form-item>
      <el-form-item label="借书证号" prop="card_no">
        <el-input v-model="form.card_no" :disabled="isEdit" />
      </el-form-item>
      <el-form-item label="类型" prop="reader_type">
        <el-select v-model="form.reader_type">
          <el-option label="学生" value="student" />
          <el-option label="教师" value="teacher" />
        </el-select>
      </el-form-item>
      <el-form-item label="最大借阅" prop="max_borrow">
        <el-input-number v-model="form.max_borrow" :min="1" :max="20" />
      </el-form-item>
      <el-form-item label="电话" prop="phone">
        <el-input v-model="form.phone" />
      </el-form-item>
      <el-form-item label="邮箱" prop="email">
        <el-input v-model="form.email" />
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
import { getReaders, createReader, updateReader, deleteReader } from '../../api/reader'

const list = ref([])
const loading = ref(false)
const keyword = ref('')
const dialogVisible = ref(false)
const isEdit = ref(false)
const formRef = ref(null)
const form = reactive({
  id: null, name: '', card_no: '', reader_type: 'student',
  max_borrow: 5, phone: '', email: '',
})
const rules = {
  name: [{ required: true, message: '请输入姓名', trigger: 'blur' }],
  card_no: [{ required: true, message: '请输入借书证号', trigger: 'blur' }],
}

onMounted(fetchData)

async function fetchData() {
  loading.value = true
  try {
    const res = await getReaders({ keyword: keyword.value })
    list.value = res.data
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
    Object.assign(form, { id: null, name: '', card_no: '', reader_type: 'student', max_borrow: 5, phone: '', email: '' })
  }
  dialogVisible.value = true
}

async function handleSave() {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return
  const data = { ...form }
  delete data.id
  if (isEdit.value) {
    await updateReader(form.id, data)
  } else {
    await createReader(data)
  }
  ElMessage.success(isEdit.value ? '更新成功' : '新增成功')
  dialogVisible.value = false
  fetchData()
}

async function handleDelete(id) {
  await ElMessageBox.confirm('确定停用该读者？', '提示', { type: 'warning' })
  await deleteReader(id)
  ElMessage.success('已停用')
  fetchData()
}
</script>

<style scoped>
.card-header { display: flex; justify-content: space-between; align-items: center; }
</style>
