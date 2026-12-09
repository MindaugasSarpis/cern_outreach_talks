<script setup>
// <QuoteSlide who="Ken Olsen, DEC, 1977">There is no reason …</QuoteSlide>
// A quotation the speaker reads out, on black, the words arriving one line at a time.
defineProps({ who: { type: String, default: '' } })
</script>
<template>
  <div class="kit-quote"><div class="kit-quote-text">“<slot />”</div><div v-if="who" class="kit-quote-who">{{ who }}</div></div>
</template>
