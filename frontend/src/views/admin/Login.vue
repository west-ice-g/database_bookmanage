<template>
  <div class="login-wrapper">
    <el-card class="login-card">
      <h2>图书管理系统</h2>
      <el-tabs v-model="loginType" class="login-tabs">
        <el-tab-pane label="管理员" name="admin" />
        <el-tab-pane label="读者" name="reader" />
      </el-tabs>
      <el-form :model="form" :rules="rules" ref="formRef" label-width="0" :key="loginType">
        <el-form-item prop="account">
          <el-input
            v-model="form.account"
            :placeholder="loginType === 'admin' ? '用户名' : '借书证号'"
            prefix-icon="User"
          />
        </el-form-item>
        <el-form-item prop="password">
          <el-input
            v-model="form.password" type="password" placeholder="密码"
            prefix-icon="Lock" @keyup.enter="handleLogin"
          />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" style="width: 100%" @click="handleLogin" :loading="loading">
            登录
          </el-button>
        </el-form-item>
        <el-form-item style="margin-bottom: 0">
          <span class="link-text">
            还没有账号？<router-link to="/register">立即注册</router-link>
          </span>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup>
import { ref, reactive, watch } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { login } from '../../api/admin'
import { readerLogin } from '../../api/reader'

const router = useRouter()
const formRef = ref(null)
const loading = ref(false)
const loginType = ref('admin')
const form = reactive({ account: 'admin', password: 'admin123' })

const rules = {
  account: [{ required: true, message: loginType.value === 'admin' ? '请输入用户名' : '请输入借书证号', trigger: 'blur' }],
  password: [{ required: true, message: '请输入密码', trigger: 'blur' }],
}

watch(loginType, (val) => {
  form.account = val === 'admin' ? 'admin' : ''
  form.password = val === 'admin' ? 'admin123' : ''
  formRef.value?.clearValidate()
})

async function handleLogin() {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return
  loading.value = true
  try {
    if (loginType.value === 'admin') {
      const res = await login({ username: form.account, password: form.password })
      localStorage.setItem('token', res.data.access_token)
      localStorage.setItem('username', res.data.username)
      localStorage.setItem('role', res.data.role)
      localStorage.setItem('avatar', res.data.avatar || '')
    } else {
      const res = await readerLogin({ card_no: form.account, password: form.password })
      localStorage.setItem('token', res.data.access_token)
      localStorage.setItem('username', res.data.name)
      localStorage.setItem('role', 'reader')
      localStorage.setItem('avatar', res.data.avatar || '')
    }
    ElMessage.success('登录成功')
    router.push('/dashboard')
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.login-wrapper {
  display: flex; justify-content: center; align-items: center;
  height: 100vh; background: #f0f2f5;
}
.login-card {
  width: 400px; text-align: center;
}
.login-card h2 {
  margin-bottom: 16px; color: #303133;
}
.login-tabs {
  margin-bottom: 8px;
}
.link-text {
  font-size: 14px; color: #909399;
}
.link-text a {
  color: #409eff; text-decoration: none;
}
</style>
