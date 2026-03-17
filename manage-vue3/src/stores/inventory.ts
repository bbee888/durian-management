import { defineStore } from 'pinia';
import { ref, computed } from 'vue';

export interface DurianItem {
  id: string;
  number: string;
  weight: string;
  status: 'Available' | 'Assigned' | 'Sorted';
  createdAt: Date;
}

export const useInventoryStore = defineStore('inventory', () => {
  //状态
  const items = ref<DurianItem[]>([
    {
      id: '#1204',
      number: 'MSK-2023-001',
      weight: '1,850g',
      status: 'Available',
      createdAt: new Date(),
    },
    {
      id: '#1205',
      number: 'MSK-2023-002',
      weight: '2,100g',
      status: 'Assigned',
      createdAt: new Date(),
    },
    {
      id: '#1206',
      number: 'D24-2023-088',
      weight: '1,420g',
      status: 'Available',
      createdAt: new Date(),
    },
    {
      id: '#1207',
      number: 'MSK-2023-005',
      weight: '1,990g',
      status: 'Available',
      createdAt: new Date(),
    },
  ]);

  const searchQuery = ref('');

  //计算属性
  const filteredItems = computed(() => {
    if (!searchQuery.value) return items.value;
    return items.value.filter(
      item =>
        item.number.toLowerCase().includes(searchQuery.value.toLowerCase()) ||
        item.id.toLowerCase().includes(searchQuery.value.toLowerCase())
    );
  });

  const availableCount = computed(
    () => items.value.filter(item => item.status === 'Available').length
  );

  const assignedCount = computed(
    () => items.value.filter(item => item.status === 'Assigned').length
  );

  const sortedCount = computed(() => items.value.filter(item => item.status === 'Sorted').length);

  //动作
  const addItem = (number: string, weight: string) => {
    const newId = `#${Math.floor(1000 + Math.random() * 9000)}`;
    const newItem: DurianItem = {
      id: newId,
      number,
      weight: `${weight}g`,
      status: 'Available',
      createdAt: new Date(),
    };
    items.value.push(newItem);
    return newItem;
  };

  const removeItem = (id: string) => {
    const index = items.value.findIndex(item => item.id === id);
    if (index > -1) {
      items.value.splice(index, 1);
      return true;
    }
    return false;
  };

  const updateItemStatus = (id: string, status: DurianItem['status']) => {
    const item = items.value.find(item => item.id === id);
    if (item) {
      item.status = status;
      return true;
    }
    return false;
  };

  const setSearchQuery = (query: string) => {
    searchQuery.value = query;
  };

  const clearAvailableItems = () => {
    items.value = items.value.filter(item => item.status !== 'Available');
  };

  const clearAllItems = () => {
    items.value = [];
  };

  return {
    //状态
    items,
    searchQuery,

    //计算属性
    filteredItems,
    availableCount,
    assignedCount,
    sortedCount,

    // 动作
    addItem,
    removeItem,
    updateItemStatus,
    setSearchQuery,
    clearAvailableItems,
    clearAllItems,
  };
});
