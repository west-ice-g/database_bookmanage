<template>
  <div>
    <el-row :gutter="20" v-if="role !== 'reader'">
      <el-col :span="6" v-for="item in stats" :key="item.label">
        <el-card class="stat-card">
          <div class="stat-value">{{ item.value }}</div>
          <div class="stat-label">{{ item.label }}</div>
        </el-card>
      </el-col>
    </el-row>
    <el-row :gutter="20" v-else>
      <el-col :span="6" v-for="item in readerStats" :key="item.label">
        <el-card class="stat-card">
          <div class="stat-value">{{ item.value }}</div>
          <div class="stat-label">{{ item.label }}</div>
        </el-card>
      </el-col>
    </el-row>
    <el-card style="margin-top: 20px">
      <template #header>
        <span v-if="role !== 'reader'">热门图书 Top 5</span>
        <span v-else>我的借阅记录</span>
      </template>
      <el-table v-if="role !== 'reader'" :data="hotBooks" stripe>
        <el-table-column prop="title" label="书名" />
        <el-table-column prop="count" label="借阅次数" width="120" />
      </el-table>
      <el-table v-else :data="myRecentBorrows" stripe>
        <el-table-column prop="book_title" label="图书" min-width="180" />
        <el-table-column prop="borrow_date" label="借书日期" width="160">
          <template #default="{ row }">{{ formatDate(row.borrow_date) }}</template>
        </el-table-column>
        <el-table-column prop="status" label="状态" width="80">
          <template #default="{ row }">
            <el-tag :type="statusType(row.status)">{{ statusText(row.status) }}</el-tag>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted, reactive } from 'vue'
import { getOverview } from '../api/admin'
import { getMyBorrows } from '../api/reader'

const role = ref(localStorage.getItem('role') || '')
const hotBooks = ref([])
const myRecentBorrows = ref([])

const stats = reactive([
  { label: '读者总数', value: 0 },
  { label: '藏书总数', value: 0 },
  { label: '借出中', value: 0 },
  { label: '逾期', value: 0 },
])

const readerStats = reactive([
  { label: '借阅中', value: 0 },
  { label: '已归还', value: 0 },
  { label: '逾期', value: 0 },
  { label: '总借阅', value: 0 },
])

onMounted(async () => {
  if (role.value !== 'reader') {
    try {
      const res = await getOverview()
      const d = res.data
      stats[0].value = d.total_readers
      stats[1].value = d.total_books
      stats[2].value = d.total_borrowing
      stats[3].value = d.overdue_count
      hotBooks.value = d.hot_books
    } catch {}
  } else {
    try {
      const res = await getMyBorrows()
      const list = res.data
      readerStats[0].value = list.filter(r => r.status === 'borrowed').length
      readerStats[1].value = list.filter(r => r.status === 'returned').length
      readerStats[2].value = list.filter(r => r.status === 'overdue').length
      readerStats[3].value = list.length
      myRecentBorrows.value = list.slice(0, 5)
    } catch {}
  }
})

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
.stat-card { text-align: center; }
.stat-value { font-size: 32px; font-weight: bold; color: #409eff; }
.stat-label { margin-top: 8px; color: #909399; }
</style>
