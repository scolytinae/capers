<script setup>
import StatisticItem from '../components/StatisticItem.vue';

let items = [
        { id: 1, name: 'Item 1' },
        { id: 2, name: 'Item 2' },
        { id: 3, name: 'Item 3' },
      ];

</script>

<template>
    <main>
      <h1>Test for</h1> 
      <StatisticItem v-for="item in items" :key="item.id" :data="item"/>
    </main>
</template>
