<template>
  <div class="login-wrapper">
    <el-card class="login-card">
      <h2>用户注册</h2>
      <el-form :model="form" :rules="rules" ref="formRef" label-width="0">
        <el-form-item prop="name">
          <el-input v-model="form.name" placeholder="姓名" prefix-icon="User" />
        </el-form-item>
        <el-form-item prop="card_no">
          <el-input v-model="form.card_no" placeholder="借书证号" prefix-icon="CreditCard" />
        </el-form-item>
        <el-form-item prop="password">
          <el-input
            v-model="form.password" type="password" placeholder="密码"
            prefix-icon="Lock" show-password
          />
        </el-form-item>
        <el-form-item prop="confirm_password">
          <el-input
            v-model="form.confirm_password" type="password" placeholder="确认密码"
            prefix-icon="Lock" show-password @keyup.enter="handleRegister"
          />
        </el-form-item>
        <el-form-item prop="phone">
          <el-input v-model="form.phone" placeholder="手机号（选填）" prefix-icon="Phone" />
        </el-form-item>
        <el-form-item prop="email">
          <el-input v-model="form.email" placeholder="邮箱（选填）" prefix-icon="Message" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" style="width: 100%" @click="handleRegister" :loading="loading">
            注册
          </el-button>
        </el-form-item>
        <el-form-item style="margin-bottom: 0">
          <span class="link-text">
            已有账号？<router-link to="/login">去登录</router-link>
          </span>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { register } from '../../api/reader'

const router = useRouter()
const formRef = ref(null)
const loading = ref(false)
const form = reactive({
  name: '',
  card_no: '',
  password: '',
  confirm_password: '',
  phone: '',
  email: '',
})

const validateConfirmPassword = (rule, value, callback) => {
  if (value !== form.password) {
    callback(new Error('两次输入的密码不一致'))
  } else {
    callback()
  }
}

const rules = {
  name: [{ required: true, message: '请输入姓名', trigger: 'blur' }],
  card_no: [{ required: true, message: '请输入借书证号', trigger: 'blur' }],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' },
    { min: 6, message: '密码长度至少6位', trigger: 'blur' },
  ],
  confirm_password: [
    { required: true, message: '请确认密码', trigger: 'blur' },
    { validator: validateConfirmPassword, trigger: 'blur' },
  ],
}

async function handleRegister() {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return
  loading.value = true
  try {
    await register(form)
    ElMessage.success('注册成功，请登录')
    router.push('/login')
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
  margin-bottom: 24px; color: #303133;
}
.link-text {
  font-size: 14px; color: #909399;
}
.link-text a {
  color: #409eff; text-decoration: none;
}
</style>
