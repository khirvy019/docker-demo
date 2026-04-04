<template>
  <q-page padding>
    <div class="container">
      <div class="row items-center q-mb-md">
        <div class="text-h5">Todo Lists</div>
        <q-space />
        <q-btn color="primary" icon="add" label="New List" @click="openNewListDialog" />
      </div>
      
      <q-card v-if="todoLists.length > 0" flat bordered>
        <q-item 
          v-for="list in todoLists" 
          :key="list.id" 
          clickable 
          @click="$router.push(`/list/${list.id}`)"
        >
          <q-item-section>
            <q-item-label class="text-subtitle1 text-weight-medium">{{ list.name }}</q-item-label>
            <q-linear-progress 
              :value="list.item_count ? list.completed_count / list.item_count : 0" 
              :color="list.completed_count === list.item_count && list.item_count ? 'positive' : 'primary'"
              class="q-mt-xs"
            />
            <q-item-label caption>
              {{ list.completed_count }}/{{ list.item_count }} completed
            </q-item-label>
          </q-item-section>
          <q-item-section side>
            <q-btn flat round dense icon="delete" color="grey" @click.stop="deleteList(list.id)" />
          </q-item-section>
        </q-item>
      </q-card>

      <q-card v-else class="text-center q-pa-xl text-grey">
        No lists yet. Create your first list!
      </q-card>

      <q-dialog v-model="newListDialog">
        <q-card style="min-width: 300px">
          <q-card-section>
            <div class="text-h6">New List</div>
          </q-card-section>
          <q-card-section>
            <q-input v-model="newListName" dense outlined autofocus placeholder="List name" @keyup.enter="createList" />
          </q-card-section>
          <q-card-actions align="right">
            <q-btn flat label="Cancel" v-close-popup />
            <q-btn color="primary" label="Create" @click="createList" :disable="!newListName.trim()" />
          </q-card-actions>
        </q-card>
      </q-dialog>
    </div>
  </q-page>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { api } from 'src/boot/axios';

const fetchingLists = ref(false);
const todoLists = ref([]);

const newListDialog = ref(false);
const newListName = ref('');

onMounted(() => {
  fetchTodoLists();
});

function openNewListDialog() {
  newListName.value = '';
  newListDialog.value = true;
}

async function fetchTodoLists() {
  fetchingLists.value = true;
  try {
    const response = await api.get('api/todos/lists/');
    todoLists.value = response.data;
  } finally {
    fetchingLists.value = false;
  }
}

async function createList() {
  if (!newListName.value.trim()) return;
  try {
    const response = await api.post('api/todos/lists/', { name: newListName.value.trim() });
    todoLists.value.push(response.data);
    newListDialog.value = false;
  } catch (e) {
    console.error(e);
  }
}

async function deleteList(id) {
  try {
    await api.delete(`api/todos/lists/${id}/`);
    todoLists.value = todoLists.value.filter(l => l.id !== id);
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
