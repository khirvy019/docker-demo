<template>
  <q-page padding>
    <div class="container">
      <div class="row items-center q-mb-md">
        <q-btn flat round icon="arrow_back" @click="$router.push('/')" />
        <div class="text-h5 q-ml-sm text-weight-medium">{{ todoList?.name }}</div>
        <q-space />
        <q-btn flat round dense icon="edit" @click="openEditListDialog" />
        <q-btn flat round dense icon="delete" color="grey" @click="deleteList" />
      </div>
      
      <q-card v-if="!fetchingItems" flat bordered class="items-list">
        <q-item v-for="item in todoItems" :key="item.id" class="item-row">
          <q-item-section side>
            <q-checkbox v-model="item.done" @update:model-value="toggleDone(item)" />
          </q-item-section>
          <q-item-section>
            <q-item-label :class="{ 'text-strike text-grey-6': item.done }">{{ item.description }}</q-item-label>
          </q-item-section>
          <q-item-section side>
            <div class="row q-gutter-xs">
              <q-btn flat round dense size="sm" icon="edit" color="grey" @click="editItem(item)" />
              <q-btn flat round dense size="sm" icon="delete" color="grey" @click="deleteItem(item.id)" />
            </div>
          </q-item-section>
        </q-item>
        <q-item v-if="todoItems.length === 0">
          <q-item-section class="text-grey text-center">No items yet</q-item-section>
        </q-item>
        <q-separator />
        <q-card-section>
          <q-input 
            v-model="newItemDescription" 
            dense 
            outlined 
            placeholder="Add new item..." 
            @keyup.enter="createItem"
          >
            <template v-slot:append>
              <q-btn color="primary" dense flat label="Add" @click="createItem" :disable="!newItemDescription.trim()" />
            </template>
          </q-input>
        </q-card-section>
      </q-card>
      <div v-else class="text-center q-pa-xl">
        <q-spinner size="lg" />
      </div>

      <q-dialog v-model="editDialog">
        <q-card style="min-width: 300px">
          <q-card-section>
            <div class="text-h6">Edit Item</div>
          </q-card-section>
          <q-card-section>
            <q-input v-model="editingItem.description" dense outlined autofocus @keyup.enter="saveItem" />
          </q-card-section>
          <q-card-actions align="right">
            <q-btn flat label="Cancel" v-close-popup />
            <q-btn color="primary" label="Save" @click="saveItem" />
          </q-card-actions>
        </q-card>
      </q-dialog>

      <q-dialog v-model="editListDialog">
        <q-card style="min-width: 300px">
          <q-card-section>
            <div class="text-h6">Edit List</div>
          </q-card-section>
          <q-card-section>
            <q-input v-model="editingListName" dense outlined autofocus @keyup.enter="saveList" />
          </q-card-section>
          <q-card-actions align="right">
            <q-btn flat label="Cancel" v-close-popup />
            <q-btn color="primary" label="Save" @click="saveList" />
          </q-card-actions>
        </q-card>
      </q-dialog>
    </div>
  </q-page>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import { api } from 'src/boot/axios';

const route = useRoute();
const router = useRouter();

const todoList = ref(null);
const todoItems = ref([]);
const fetchingItems = ref(false);

const newItemDescription = ref('');
const editDialog = ref(false);
const editingItem = ref({ id: null, description: '' });
const editListDialog = ref(false);
const editingListName = ref('');

onMounted(() => {
  fetchList();
  fetchItems();
});

async function fetchList() {
  try {
    const response = await api.get(`api/todos/lists/${route.params.id}/`);
    todoList.value = response.data;
  } catch (e) {
    console.error(e);
    router.push('/');
  }
}

async function fetchItems() {
  fetchingItems.value = true;
  try {
    const response = await api.get('api/todos/items/', {
      params: { todo_list_id: route.params.id }
    });
    todoItems.value = response.data;
  } finally {
    fetchingItems.value = false;
  }
}

async function createItem() {
  if (!newItemDescription.value.trim()) return;
  try {
    const response = await api.post('api/todos/items/', {
      description: newItemDescription.value.trim(),
      todo_list: route.params.id
    });
    todoItems.value.push(response.data);
    newItemDescription.value = '';
    todoList.value.item_count++;
  } catch (e) {
    console.error(e);
  }
}

async function deleteItem(id) {
  try {
    await api.delete(`api/todos/items/${id}/`);
    todoItems.value = todoItems.value.filter(i => i.id !== id);
    todoList.value.item_count--;
  } catch (e) {
    console.error(e);
  }
}

function editItem(item) {
  editingItem.value = { id: item.id, description: item.description };
  editDialog.value = true;
}

async function saveItem() {
  try {
    const response = await api.patch(`api/todos/items/${editingItem.value.id}/`, {
      description: editingItem.value.description
    });
    const index = todoItems.value.findIndex(i => i.id === editingItem.value.id);
    if (index !== -1) {
      todoItems.value[index] = { ...todoItems.value[index], description: response.data.description };
    }
    editDialog.value = false;
  } catch (e) {
    console.error(e);
  }
}

async function toggleDone(item) {
  try {
    await api.patch(`api/todos/items/${item.id}/`, { done: item.done });
    if (item.done) {
      todoList.value.completed_count++;
    } else {
      todoList.value.completed_count--;
    }
  } catch (e) {
    console.error(e);
  }
}

function openEditListDialog() {
  editingListName.value = todoList.value.name;
  editListDialog.value = true;
}

async function saveList() {
  try {
    await api.patch(`api/todos/lists/${route.params.id}/`, { name: editingListName.value });
    todoList.value.name = editingListName.value;
    editListDialog.value = false;
  } catch (e) {
    console.error(e);
  }
}

async function deleteList() {
  try {
    await api.delete(`api/todos/lists/${route.params.id}/`);
    router.push('/');
  } catch (e) {
    console.error(e);
  }
}
</script>

<style lang="scss" scoped>
.container {
  width: min(90vw, 600px);
  margin: 0 auto;
}
</style>
