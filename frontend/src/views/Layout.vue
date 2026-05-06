<template>
  <el-container class="layout-container">
    <el-aside width="220px">
      <div class="logo">图书管理系统</div>
      <el-menu
        :default-active="$route.path"
        router
        background-color="#304156"
        text-color="#bfcbd9"
        active-text-color="#409eff"
      >
        <el-menu-item index="/dashboard">
          <el-icon><DataAnalysis /></el-icon>
          <span>首页概览</span>
        </el-menu-item>
        <el-menu-item index="/books">
          <el-icon><Reading /></el-icon>
          <span>图书管理</span>
        </el-menu-item>
        <el-menu-item index="/readers">
          <el-icon><User /></el-icon>
          <span>读者管理</span>
        </el-menu-item>
        <el-menu-item index="/borrows">
          <el-icon><Document /></el-icon>
          <span>借阅记录</span>
        </el-menu-item>
        <el-menu-item index="/borrow/new">
          <el-icon><Plus /></el-icon>
          <span>借书登记</span>
        </el-menu-item>
      </el-menu>
    </el-aside>
    <el-container>
      <el-header>
        <span class="header-title">{{ $route.meta.title }}</span>
        <el-button type="danger" size="small" @click="logout">退出登录</el-button>
      </el-header>
      <el-main>
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>

<script setup>
import { useRouter } from 'vue-router'

const router = useRouter()

function logout() {
  localStorage.removeItem('token')
  router.push('/login')
}
</script>

<style>
* { margin: 0; padding: 0; box-sizing: border-box; }
.layout-container { height: 100vh; }
.el-aside { background-color: #304156; overflow: hidden; }
.logo {
  color: #fff; text-align: center; line-height: 60px;
  font-size: 18px; font-weight: bold; border-bottom: 1px solid #1e2d3d;
}
.el-header {
  display: flex; align-items: center; justify-content: space-between;
  background: #fff; border-bottom: 1px solid #e6e6e6; padding: 0 20px;
}
.header-title { font-size: 16px; }
.el-main { background: #f0f2f5; padding: 20px; }
</style>
