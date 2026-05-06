<template>
  <div>
    <el-card style="margin-bottom: 20px">
      <template #header>头像</template>
      <div style="text-align: center; padding: 10px 0;">
        <input
          type="file"
          ref="avatarInput"
          accept="image/*"
          style="display: none"
          @change="handleAvatarChange"
        />
        <img :src="avatarUrl" class="profile-avatar" @click="$refs.avatarInput.click()" title="点击更换头像" />
        <p style="color: #909399; font-size: 13px; margin-top: 8px;">点击图片更换头像</p>
      </div>
    </el-card>

    <el-card style="margin-bottom: 20px">
      <template #header>个人信息</template>
      <el-form :model="form" ref="formRef" label-width="100px" style="max-width: 400px">
        <el-form-item label="姓名">
          <el-input v-model="info.name" disabled />
        </el-form-item>
        <el-form-item label="借书证号">
          <el-input v-model="info.card_no" disabled />
        </el-form-item>
        <el-form-item label="读者类型">
          <el-input :value="info.reader_type === 'student' ? '学生' : '教师'" disabled />
        </el-form-item>
        <el-form-item label="手机号" prop="phone">
          <el-input v-model="form.phone" placeholder="请输入手机号" />
        </el-form-item>
        <el-form-item label="邮箱" prop="email">
          <el-input v-model="form.email" placeholder="请输入邮箱" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleSave" :loading="saving">保存</el-button>
        </el-form-item>
      </el-form>
    </el-card>

    <el-card>
      <template #header>修改密码</template>
      <el-form :model="pwdForm" :rules="pwdRules" ref="pwdFormRef" label-width="100px" style="max-width: 400px">
        <el-form-item label="旧密码" prop="old_password">
          <el-input v-model="pwdForm.old_password" type="password" show-password />
        </el-form-item>
        <el-form-item label="新密码" prop="new_password">
          <el-input v-model="pwdForm.new_password" type="password" show-password />
        </el-form-item>
        <el-form-item label="确认密码" prop="confirm_password">
          <el-input v-model="pwdForm.confirm_password" type="password" show-password />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleChangePwd" :loading="pwdLoading">修改密码</el-button>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, computed } from 'vue'
import { ElMessage } from 'element-plus'
import { getMyInfo, updateMyProfile, changeMyPassword, uploadReaderAvatar } from '../../api/reader'

const info = reactive({ name: '', card_no: '', reader_type: '', avatar: '' })
const form = reactive({ phone: '', email: '' })
const formRef = ref(null)
const saving = ref(false)
const avatarInput = ref(null)

const avatarUrl = computed(() => {
  if (info.avatar) {
    return `/api/uploads/avatars/${info.avatar}`
  }
  return '/api/uploads/avatars/default.jpg'
})

const pwdFormRef = ref(null)
const pwdLoading = ref(false)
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

onMounted(async () => {
  try {
    const res = await getMyInfo()
    const d = res.data
    info.name = d.name
    info.card_no = d.card_no
    info.reader_type = d.reader_type
    info.avatar = d.avatar || ''
    form.phone = d.phone || ''
    form.email = d.email || ''
  } catch {}
})

async function handleAvatarChange(e) {
  const file = e.target.files[0]
  if (!file) return
  try {
    const res = await uploadReaderAvatar(file)
    info.avatar = res.data.avatar
    localStorage.setItem('avatar', res.data.avatar)
    ElMessage.success('头像更新成功')
  } catch {}
}

async function handleSave() {
  saving.value = true
  try {
    await updateMyProfile({ phone: form.phone, email: form.email })
    ElMessage.success('保存成功')
  } finally {
    saving.value = false
  }
}

async function handleChangePwd() {
  const valid = await pwdFormRef.value.validate().catch(() => false)
  if (!valid) return
  pwdLoading.value = true
  try {
    await changeMyPassword(pwdForm)
    ElMessage.success('密码修改成功')
    pwdForm.old_password = ''
    pwdForm.new_password = ''
    pwdForm.confirm_password = ''
  } finally {
    pwdLoading.value = false
  }
}
</script>

<style scoped>
.profile-avatar {
  width: 80px; height: 80px; border-radius: 50%; object-fit: cover;
  cursor: pointer; border: 3px solid #e6e6e6;
}
.profile-avatar:hover { border-color: #409eff; }
</style>
