<script setup>

defineProps({

    trek: Object

})

</script>

<template>

<div class="card shadow">

    <div class="card-body">

        <h4>{{ trek.name }}</h4>

        <p>{{ trek.location }}</p>

        <p>{{ trek.difficulty }}</p>

        <p>{{ trek.duration }} Days</p>

        <p>{{ trek.available_slots }} Slots</p>

        <button class="btn btn-success">
            Book Now
        </button>

    </div>

</div>

</template>