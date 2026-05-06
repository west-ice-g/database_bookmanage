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

        <template v-if="role === 'reader'">
          <el-menu-item index="/my-borrows">
            <el-icon><Document /></el-icon>
            <span>我的借阅</span>
          </el-menu-item>
          <el-menu-item index="/my-profile">
            <el-icon><User /></el-icon>
            <span>个人中心</span>
          </el-menu-item>
        </template>

        <template v-else>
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
        </template>
      </el-menu>
    </el-aside>
    <el-container>
      <el-header>
        <span class="header-title">{{ $route.meta.title }}</span>
        <div style="display: flex; align-items: center;">
          <input
            type="file"
            ref="fileInput"
            accept="image/*"
            style="display: none"
            @change="handleAvatarChange"
          />
          <img :src="avatarUrl" class="avatar-img" @click="$refs.fileInput.click()" title="点击更换头像" />
          <el-dropdown @command="handleCommand">
            <span class="header-user">
              {{ username }} <el-icon><ArrowDown /></el-icon>
            </span>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item command="password">修改密码</el-dropdown-item>
                <el-dropdown-item command="logout" divided>退出登录</el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
        </div>
      </el-header>
      <el-main>
        <router-view />
      </el-main>

      <!-- 修改密码弹窗 -->
      <el-dialog v-model="pwdDialogVisible" title="修改密码" width="400px">
        <el-form :model="pwdForm" :rules="pwdRules" ref="pwdFormRef" label-width="80px">
          <el-form-item label="旧密码" prop="old_password">
            <el-input v-model="pwdForm.old_password" type="password" show-password />
          </el-form-item>
          <el-form-item label="新密码" prop="new_password">
            <el-input v-model="pwdForm.new_password" type="password" show-password />
          </el-form-item>
          <el-form-item label="确认密码" prop="confirm_password">
            <el-input v-model="pwdForm.confirm_password" type="password" show-password />
          </el-form-item>
        </el-form>
        <template #footer>
          <el-button @click="pwdDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="handleChangePwd" :loading="pwdLoading">确认</el-button>
        </template>
      </el-dialog>
    </el-container>
  </el-container>
</template>

<script setup>
import { ref, reactive, computed } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { changeAdminPassword, uploadAdminAvatar } from '../api/admin'
import { changeMyPassword, uploadReaderAvatar } from '../api/reader'

const router = useRouter()
const role = ref(localStorage.getItem('role') || '')
const username = ref(localStorage.getItem('username') || '')
const avatar = ref(localStorage.getItem('avatar') || '')
const fileInput = ref(null)

const avatarUrl = computed(() => {
  if (avatar.value) {
    return `/api/uploads/avatars/${avatar.value}`
  }
  return '/api/uploads/avatars/default.jpg'
})

const pwdDialogVisible = ref(false)
const pwdLoading = ref(false)
const pwdFormRef = ref(null)
const pwdForm = reactive({ old_password: '', new_password: '', confirm_password: '' })

const validateConfirm = (rule, value, callback) => {
  if (value !== pwdForm.new_password) {
    callback(new Error('两次输入的新密码不一致'))
  } else {
    callback()
  }
}

const pwdRules = {
  old_password: [{ required: true, message: '请输入旧密码', trigger: 'blur' }],
  new_password: [
    { required: true, message: '请输入新密码', trigger: 'blur' },
    { min: 6, message: '密码长度至少6位', trigger: 'blur' },
  ],
  confirm_password: [
    { required: true, message: '请确认新密码', trigger: 'blur' },
    { validator: validateConfirm, trigger: 'blur' },
  ],
}

async function handleAvatarChange(e) {
  const file = e.target.files[0]
  if (!file) return
  try {
    let res
    if (role.value === 'reader') {
      res = await uploadReaderAvatar(file)
    } else {
      res = await uploadAdminAvatar(file)
    }
    avatar.value = res.data.avatar
    localStorage.setItem('avatar', res.data.avatar)
    ElMessage.success('头像更新成功')
  } catch {}
}

function handleCommand(cmd) {
  if (cmd === 'password') {
    pwdForm.old_password = ''
    pwdForm.new_password = ''
    pwdForm.confirm_password = ''
    pwdDialogVisible.value = true
  } else if (cmd === 'logout') {
    logout()
  }
}

async function handleChangePwd() {
  const valid = await pwdFormRef.value.validate().catch(() => false)
  if (!valid) return
  pwdLoading.value = true
  try {
    if (role.value === 'reader') {
      await changeMyPassword(pwdForm)
    } else {
      await changeAdminPassword(pwdForm)
    }
    ElMessage.success('密码修改成功')
    pwdDialogVisible.value = false
  } finally {
    pwdLoading.value = false
  }
}

function logout() {
  localStorage.removeItem('token')
  localStorage.removeItem('username')
  localStorage.removeItem('role')
  localStorage.removeItem('avatar')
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
.avatar-img {
  width: 36px; height: 36px; border-radius: 50%; object-fit: cover;
  cursor: pointer; margin-right: 8px; border: 2px solid #e6e6e6;
}
.avatar-img:hover { border-color: #409eff; }
.header-user {
  cursor: pointer; color: #409eff; display: flex; align-items: center; gap: 4px;
}
.el-main { background: #f0f2f5; padding: 20px; }
</style>
