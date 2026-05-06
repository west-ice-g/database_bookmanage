<template>
  <div>
    <el-row :gutter="20">
      <el-col :span="6" v-for="item in stats" :key="item.label">
        <el-card class="stat-card">
          <div class="stat-value">{{ item.value }}</div>
          <div class="stat-label">{{ item.label }}</div>
        </el-card>
      </el-col>
    </el-row>
    <el-card style="margin-top: 20px">
      <template #header>热门图书 Top 5</template>
      <el-table :data="hotBooks" stripe>
        <el-table-column prop="title" label="书名" />
        <el-table-column prop="count" label="借阅次数" width="120" />
      </el-table>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted, reactive } from 'vue'
import { getOverview } from '../api/admin'

const hotBooks = ref([])
const stats = reactive([
  { label: '读者总数', value: 0 },
  { label: '藏书总数', value: 0 },
  { label: '借出中', value: 0 },
  { label: '逾期', value: 0 },
])

onMounted(async () => {
  try {
    const res = await getOverview()
    const d = res.data
    stats[0].value = d.total_readers
    stats[1].value = d.total_books
    stats[2].value = d.total_borrowing
    stats[3].value = d.overdue_count
    hotBooks.value = d.hot_books
  } catch {}
})
</script>

<style scoped>
.stat-card { text-align: center; }
.stat-value { font-size: 32px; font-weight: bold; color: #409eff; }
.stat-label { margin-top: 8px; color: #909399; }
</style>
