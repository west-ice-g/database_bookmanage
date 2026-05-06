<template>
  <el-card>
    <template #header>
      <div class="card-header">
        <span>借阅记录</span>
        <el-select v-model="filterStatus" placeholder="状态筛选" clearable style="width: 140px" @change="fetchData">
          <el-option label="借出中" value="borrowed" />
          <el-option label="已归还" value="returned" />
          <el-option label="逾期" value="overdue" />
        </el-select>
      </div>
    </template>
    <el-table :data="list" stripe v-loading="loading">
      <el-table-column prop="id" label="编号" width="60" />
      <el-table-column prop="reader_name" label="读者" width="100" />
      <el-table-column prop="book_title" label="图书" min-width="180" />
      <el-table-column prop="borrow_date" label="借书日期" width="160">
        <template #default="{ row }">{{ formatDate(row.borrow_date) }}</template>
      </el-table-column>
      <el-table-column prop="due_date" label="应还日期" width="160">
        <template #default="{ row }">{{ formatDate(row.due_date) }}</template>
      </el-table-column>
      <el-table-column prop="return_date" label="实还日期" width="160">
        <template #default="{ row }">{{ row.return_date ? formatDate(row.return_date) : '-' }}</template>
      </el-table-column>
      <el-table-column prop="status" label="状态" width="80">
        <template #default="{ row }">
          <el-tag :type="statusType(row.status)">{{ statusText(row.status) }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column label="操作" width="80">
        <template #default="{ row }">
          <el-button
            v-if="row.status === 'borrowed' || row.status === 'overdue'"
            size="small" type="success" @click="handleReturn(row.id)"
          >还书</el-button>
        </template>
      </el-table-column>
    </el-table>
  </el-card>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { getBorrows, returnBook } from '../../api/borrow'

const list = ref([])
const loading = ref(false)
const filterStatus = ref('')

onMounted(fetchData)

async function fetchData() {
  loading.value = true
  try {
    const params = {}
    if (filterStatus.value) params.status = filterStatus.value
    const res = await getBorrows(params)
    list.value = res.data
  } finally {
    loading.value = false
  }
}

async function handleReturn(id) {
  try {
    await returnBook(id)
    ElMessage.success('还书成功')
    fetchData()
  } catch {}
}

function formatDate(str) {
  if (!str) return ''
  return str.replace('T', ' ').slice(0, 19)
}

function statusType(status) {
  return { borrowed: 'primary', returned: 'success', overdue: 'danger' }[status]
}

function statusText(status) {
  return { borrowed: '借出', returned: '已还', overdue: '逾期' }[status]
}
</script>

<style scoped>
.card-header { display: flex; justify-content: space-between; align-items: center; }
</style>
