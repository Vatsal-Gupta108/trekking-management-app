<script setup>

import { ref } from "vue"

const search = ref("")

</script>

<template>

<input

class="form-control"

placeholder="Search Trek"

v-model="search"

/>

</template>