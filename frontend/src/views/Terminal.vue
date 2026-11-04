<template>
  <div class="terminal-page">
    <h1>Python Терминал</h1>
    <p class="hint">Доступны библиотеки: pandas, numpy, datetime, json</p>

    <div class="terminal">
      <div class="terminal-output" ref="outputRef">
        <div
          v-for="(line, i) in output"
          :key="i"
          :class="['line', line.type]"
        >
          <span v-if="line.type === 'input'" class="prompt">&gt;&gt;&gt;</span>
          <pre>{{ line.text }}</pre>
        </div>
      </div>

      <textarea
        v-model="code"
        @keydown.ctrl.enter.prevent="runCode"
        placeholder="Напиши Python код и нажми Ctrl+Enter..."
        class="terminal-input"
        spellcheck="false"
      ></textarea>

      <div class="buttons">
        <button class="btn" @click="runCode" :disabled="running">
          {{ running ? 'Выполняется...' : 'Запустить (Ctrl+Enter)' }}
        </button>
        <button class="btn btn-secondary" @click="resetEnv" :disabled="running">
          Сбросить окружение
        </button>
        <button class="btn btn-secondary" @click="clearOutput">
          Очистить
        </button>
      </div>
    </div>
  </div>
</template>

<script>
import api from '../api.js'

export default {
  name: 'Terminal',
  data() {
    return {
      code: `import pandas as pd
import numpy as np

# Создадим DataFrame
df = pd.DataFrame({
    'A': np.random.randint(1, 100, 5),
    'B': np.random.randn(5)
})
print(df)
print("\nСреднее:")
print(df.mean())`,
      output: [
        { type: 'info', text: 'Добро пожаловать в Python терминал MLOps Academy!' },
        { type: 'info', text: 'Нажми Ctrl+Enter для выполнения кода.' }
      ],
      running: false
    }
  },
  methods: {
    async runCode() {
      if (!this.code.trim()) return
      this.running = true
      this.output.push({ type: 'input', text: this.code })

      try {
        const res = await api.post('/api/code/execute', { code: this.code })
        if (res.data.output) {
          this.output.push({ type: 'output', text: res.data.output })
        }
        if (res.data.error) {
          this.output.push({ type: 'error', text: res.data.error })
        }
      } catch (e) {
        this.output.push({ type: 'error', text: e.response?.data?.error || 'Ошибка сервера' })
      } finally {
        this.running = false
        this.scrollToBottom()
      }
    },
    async resetEnv() {
      try {
        await api.post('/api/code/reset')
        this.output.push({ type: 'info', text: 'Окружение сброшено' })
      } catch (e) {
        this.output.push({ type: 'error', text: 'Не удалось сбросить окружение' })
      }
      this.scrollToBottom()
    },
    clearOutput() {
      this.output = []
    },
    scrollToBottom() {
      this.$nextTick(() => {
        const el = this.$refs.outputRef
        if (el) el.scrollTop = el.scrollHeight
      })
    }
  }
}
</script>

<style scoped>
.terminal-page {
  max-width: 900px;
}

.hint {
  color: #666;
  margin-bottom: 1rem;
}

.terminal {
  background: #1e1e2e;
  border-radius: 12px;
  padding: 1.5rem;
  box-shadow: 0 8px 30px rgba(0,0,0,0.3);
}

.terminal-output {
  height: 320px;
  overflow-y: auto;
  background: #11111b;
  border-radius: 8px;
  padding: 1rem;
  font-family: 'Fira Code', 'Consolas', monospace;
  font-size: 0.9rem;
  margin-bottom: 1rem;
}

.line {
  margin-bottom: 0.5rem;
  white-space: pre-wrap;
  word-break: break-word;
}

.line pre {
  margin: 0;
  white-space: pre-wrap;
  word-break: break-word;
  font-family: inherit;
}

.prompt {
  color: #f38ba8;
  margin-right: 0.5rem;
  font-weight: bold;
}

.input {
  color: #cba6f7;
}

.output {
  color: #a6e3a1;
}

.error {
  color: #f38ba8;
}

.info {
  color: #89b4fa;
  font-style: italic;
}

.terminal-input {
  width: 100%;
  height: 140px;
  background: #11111b;
  color: #cdd6f4;
  border: 1px solid #313244;
  border-radius: 8px;
  padding: 1rem;
  font-family: 'Fira Code', 'Consolas', monospace;
  font-size: 0.9rem;
  resize: vertical;
  margin-bottom: 1rem;
  transition: border-color 0.3s;
}

.terminal-input:focus {
  outline: none;
  border-color: #89b4fa;
}

.buttons {
  display: flex;
  gap: 0.75rem;
  flex-wrap: wrap;
}

.btn-secondary {
  background: #45475a;
}

.btn-secondary:hover {
  background: #585b70;
}

.btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}
</style>
