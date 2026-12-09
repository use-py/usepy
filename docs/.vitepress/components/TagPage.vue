<script setup lang="ts">
import { computed, ref, onMounted } from 'vue';
import { useArticles, useUrlParams } from '../composables'

function filerArticleByTag(articles: any[], tag: string) {
  return articles.filter((article) => {
    return tag && article.tags && article.tags.includes(tag);
  });
}

const tagName = ref('')

onMounted(() => {
  tagName.value = useUrlParams(window.location.href).tag || ''
})

const articles = computed(() => filerArticleByTag(useArticles(), tagName.value))
</script>

<template>
  <div>
    标签为 <span class="font-bold text-[#6da13f]">{{ tagName }}</span> 的文章：
    <ul class="features-list" dir="auto" flex="~ col gap2 md:gap-3">
      <ListItem v-for="article in articles" :key="article.link">
        <a :href="article.link">{{ article.text }}</a>
      </ListItem>
    </ul>
  </div>
</template>
<style scoped>
.features-list li {
  list-style: none;
  display: flex;
  gap: 0.4rem;
  margin: 0;
  padding-top: 10px;
}

.features-list {
  padding: 0;
}
</style>
