<script setup>
// <NumberRow> <BigNumber at="row" … /> <BigNumber at="row" … /> </NumberRow>
// Numbers side by side in the middle of the slide (place: middle | low | high).
defineProps({ place: { type: String, default: 'middle' } })
</script>
<template><div class="kit-row" :class="`place-${place}`"><slot /></div></template>
