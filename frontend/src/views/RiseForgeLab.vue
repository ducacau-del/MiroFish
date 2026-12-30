<template>
  <main>
    <router-link to="/">← MiroFish</router-link>
    <h1>AXEL Simulation Lab — RiseForge</h1>
    <p>Planejamento local. Nenhuma IA é acionada e nenhuma simulação é executada nesta tela.</p>
    <section>
      <h2>Cenário comercial</h2>
      <label>Rodadas <input v-model.number="form.rounds" type="number" min="10" max="100"></label>
      <label>Preço médio (R$) <input v-model.number="form.price" type="number" min="0" step="0.01"></label>
      <label>Custo dos produtos (R$) <input v-model.number="form.cost" type="number" min="0" step="0.01"></label>
      <label>Comissão da academia (%) <input v-model.number="form.commission" type="number" min="0" max="100" step="0.1"></label>
      <label>Assinantes <input v-model.number="form.subscribers" type="number" min="0" step="1"></label>
      <label>Custos adicionais mensais por assinante (R$) <input v-model.number="form.extra" type="number" min="0" step="0.01"></label>
    </section>
    <section>
      <h2>Agentes</h2>
      <label v-for="agent in agents" :key="agent"><input type="checkbox" v-model="selectedAgents" :value="agent">{{ agent }}</label>
      <h2>Experimentos</h2>
      <label v-for="experiment in experiments" :key="experiment"><input type="checkbox" v-model="selectedExperiments" :value="experiment">{{ experiment }}</label>
    </section>
    <section aria-live="polite">
      <h2>Prévia econômica</h2>
      <p>Comissão: {{ money(commissionValue) }} · Contribuição por assinante: {{ money(contribution) }}</p>
      <p>Contribuição mensal: {{ money(contribution * form.subscribers) }}</p>
      <p>Sem custos fixos ou reserva tributária, salvo se incluídos nos custos adicionais. Não é lucro líquido nem previsão.</p>
      <p v-if="!valid" role="alert">Preencha valores válidos, selecione ao menos três agentes e um experimento.</p>
    </section>
    <button :disabled="!valid" @click="download">Baixar configuração JSON</button>
    <button @click="reset">Restaurar padrão</button>
  </main>
</template>
<script setup>
import { reactive, ref, computed } from 'vue'
const defaults = () => ({ rounds:10, price:180, cost:75, commission:10, subscribers:300, extra:0 })
const agents = ['Proprietário de academia','Aluno iniciante','Praticante avançado','Consumidor sensível a preço','Distribuidor','Concorrente','Analista comercial']
const experiments = ['Precificação individual vs kits','Comissão de 5%, 10% e 15%','Entrega na academia vs direta','Mensal vs anual']
const form = reactive(defaults())
const selectedAgents = ref([...agents])
const selectedExperiments = ref([...experiments])
const commissionValue = computed(() => form.price * form.commission / 100)
const contribution = computed(() => form.price - form.cost - commissionValue.value - form.extra)
const valid = computed(() => Object.values(form).every(Number.isFinite) && form.rounds >= 10 && form.rounds <= 100 && Number.isInteger(form.rounds) && form.price > 0 && form.cost >= 0 && form.commission >= 0 && form.commission <= 100 && Number.isInteger(form.subscribers) && form.subscribers >= 0 && form.extra >= 0 && selectedAgents.value.length >= 3 && selectedExperiments.value.length > 0)
const money = n => n.toLocaleString('pt-BR',{style:'currency',currency:'BRL'})
function reset(){Object.assign(form,defaults());selectedAgents.value=[...agents];selectedExperiments.value=[...experiments]}
function download(){
 if(!valid.value)return
 const payload={name:'RiseForge',language:'pt-BR',execution:'manual_only',assumptions:{...form},agents:selectedAgents.value,experiments:selectedExperiments.value}
 const url=URL.createObjectURL(new Blob([JSON.stringify(payload,null,2)],{type:'application/json'}))
 const link=document.createElement('a');link.href=url;link.download='riseforge-cenario.json';link.click();setTimeout(()=>URL.revokeObjectURL(url),1000)
}
</script>
<style scoped>
main{max-width:850px;margin:auto;padding:32px;display:grid;gap:20px;font-family:system-ui;color:inherit}
section{display:grid;gap:12px;border:1px solid #aaa;padding:20px;border-radius:12px}
label{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
input[type=number]{margin-left:auto;padding:8px;max-width:140px}
button{padding:12px;cursor:pointer}
</style>
