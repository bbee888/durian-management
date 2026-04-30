<template>
  <div>
    <div class="flex justify-between items-center mb-6">
      <h2 class="text-xl font-semibold text-gray-800">角色权限管理</h2>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
      <!-- 角色列表 -->
      <div class="bg-white rounded shadow p-4">
        <h3 class="text-lg font-semibold text-gray-800 mb-4">角色列表</h3>
        <div class="space-y-2">
          <div
            v-for="role in roles"
            :key="role.id"
            class="flex items-center justify-between p-3 rounded cursor-pointer hover:bg-gray-50"
            :class="{ 'bg-blue-50': selectedRole?.id === role.id }"
            @click="selectRole(role)"
          >
            <div>
              <p class="font-medium">{{ role.name }}</p>
              <p class="text-sm text-gray-500">{{ role.description }}</p>
            </div>
            <el-icon><ArrowRight /></el-icon>
          </div>
        </div>
      </div>

      <!-- 权限配置 -->
      <div class="lg:col-span-2 bg-white rounded shadow p-4">
        <h3 class="text-lg font-semibold text-gray-800 mb-4">
          权限配置 - {{ selectedRole?.name || '请选择角色' }}
        </h3>

        <div v-if="selectedRole" v-loading="permissionsLoading">
          <div v-for="(perms, category) in permissionsByCategory" :key="category" class="mb-6">
            <h4 class="font-medium text-gray-700 mb-3 capitalize">{{ getCategoryName(category) }}</h4>
            <el-checkbox-group v-model="selectedPermissions">
              <el-checkbox
                v-for="perm in perms"
                :key="perm.id"
                :label="perm.id"
                class="block w-full py-1"
              >
                {{ perm.name }}
              </el-checkbox>
            </el-checkbox-group>
          </div>

          <div class="flex justify-end mt-6">
            <el-button type="primary" @click="handleSavePermissions" :loading="saving">
              保存权限
            </el-button>
          </div>
        </div>

        <el-empty v-else description="请选择一个角色" />
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { ArrowRight } from '@element-plus/icons-vue'
import { adminApi } from '@/services'

const roles = ref<any[]>([])
const permissions = ref<any[]>([])
const selectedRole = ref<any>(null)
const selectedPermissions = ref<number[]>([])
const permissionsLoading = ref(false)
const saving = ref(false)

const permissionsByCategory = computed(() => {
  const grouped: Record<string, any[]> = {}
  for (const perm of permissions.value) {
    if (!grouped[perm.category]) {
      grouped[perm.category] = []
    }
    grouped[perm.category].push(perm)
  }
  return grouped
})

const getCategoryName = (category: string) => {
  const names: Record<string, string> = {
    user: '用户管理',
    dict: '字典管理',
    device: '设备管理',
    message: '消息管理',
    system: '系统管理'
  }
  return names[category] || category
}

const fetchRoles = async () => {
  try {
    roles.value = await adminApi.getRoles()
    if (roles.value.length > 0) {
      selectRole(roles.value[0])
    }
  } catch (error) {
    console.error(error)
  }
}

const fetchPermissions = async () => {
  try {
    permissions.value = await adminApi.getPermissions()
  } catch (error) {
    console.error(error)
  }
}

const selectRole = async (role: any) => {
  selectedRole.value = role
  permissionsLoading.value = true
  try {
    const res = await adminApi.getRolePermissions(role.id)
    selectedPermissions.value = (res || []).map((p: any) => p.id)
  } catch (error) {
    console.error(error)
  } finally {
    permissionsLoading.value = false
  }
}

const handleSavePermissions = async () => {
  if (!selectedRole.value) return

  saving.value = true
  try {
    await adminApi.updateRolePermissions(selectedRole.value.id, selectedPermissions.value)
    ElMessage.success('权限保存成功')
  } catch (error) {
    ElMessage.error('保存失败')
  } finally {
    saving.value = false
  }
}

onMounted(() => {
  fetchRoles()
  fetchPermissions()
})
</script>
