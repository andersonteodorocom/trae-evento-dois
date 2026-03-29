# 🧠 CONTEXTO
Crie um MVP de um app web mobile-first estilo Uber para aluguel de instrumentos musicais sob demanda.

O app deve demonstrar que é possível acessar instrumentos de forma rápida, simples e segura (com caução e seguro), sem precisar comprar.

O foco é hackathon:
- simples
- direto
- visualmente moderno
- com percepção de produto real

---

# 🎯 OBJETIVO
Fluxo em uma única tela:
1. Usuário escolhe motivo
2. Sistema busca instrumento no banco externo
3. Exibe opção disponível
4. Usuário confirma reserva
5. Feedback de sucesso

---

# ⚙️ BACKEND (SIMPLES COM DB EXTERNO)

Utilizar variáveis de ambiente (.env já existente):

- DATABASE_URL
- DB_HOST
- DB_USER
- DB_PASS
- DB_NAME

Criar endpoint simples:

GET /instrumento-disponivel

Retornar 1 instrumento aleatório do banco com:

- id
- nome
- categoria
- preco_dia
- cidade
- imagem_url

Caso não haja banco conectado:
→ fallback para mock local

---

# 🗄️ ESTRUTURA DE DADOS (SIMPLES)

Tabela sugerida: instrumentos

Campos:
- id
- nome
- categoria (violão, guitarra, baixo, cavaquinho)
- preco_dia
- cidade
- imagem_url

---

# 📱 FRONTEND (UMA ÚNICA TELA)

## 🧭 Estado inicial

### Título:
"🎸 Precisa de um instrumento agora?"

### Subtítulo:
"Alugue perto de você com garantia e seguro incluso"

---

## 🎯 BOTÕES PRINCIPAIS

Criar 3 botões grandes:

- 🎤 Tenho uma apresentação
- ✈️ Estou viajando
- 🎶 Quero testar antes de comprar

Ao clicar:
→ chamar API /instrumento-disponivel
→ exibir resultado

---

## 📦 CARD DINÂMICO

Exibir:

- Nome do instrumento
- Preço (R$ XX/dia)
- Distância (mock: "1.2 km de você")

### 🔒 SEGURANÇA (DESTAQUE)
- 💰 Caução: R$ 200
- 🛡️ Seguro básico incluso
- ⭐ Dono verificado 4.8

### 🤖 IA (FAKE)
- Badge: "Preço sugerido por IA"

---

## 🔘 AÇÃO PRINCIPAL

Botão grande:
"Reservar agora"

---

## ✅ ESTADO FINAL

Após clique:

Mostrar:

"✅ Pronto! Seu instrumento está garantido para hoje."

Subtexto:
"Retirada combinada com o proprietário"

---

# 🎨 DESIGN — GLASSMORPHISM (OBRIGATÓRIO)

Aplicar layout moderno estilo glass:

- fundo com gradiente suave (roxo/azul ou dark elegante)
- cards com:
  - background: rgba(255,255,255,0.1)
  - backdrop-blur
  - borda sutil transparente
- botões com leve glow
- sombras suaves
- cantos arredondados (border-radius alto)
- tipografia limpa e moderna

Visual deve lembrar:
- fintech moderna
- app premium

---

# 📱 UX (IMPORTANTE)

- mobile-first
- centralizado
- animações leves:
  - fade ao aparecer resultado
  - botão com hover suave
- loading curto ao buscar instrumento

---

# 🧠 LÓGICA SIMPLES

Estados:
- idle
- loading
- resultado
- confirmado

Sem navegação entre páginas.

---

# 🔒 SEGURANÇA (CONCEITO VISUAL)

Destacar claramente:

- caução como garantia
- seguro incluso
- usuário verificado

Não precisa lógica real, apenas UI convincente.

---

# 🚫 NÃO IMPLEMENTAR

- login
- pagamento real
- chat
- mapa real
- múltiplas páginas
- regras complexas de backend

---

# 🚀 DIFERENCIAL

O sistema deve transmitir:

"Alugar instrumentos pode ser tão simples quanto pedir um Uber — com segurança"

---

# 💡 NOME DO APP
JamNow

---

# 📌 RESULTADO ESPERADO

Uma aplicação:
- funcional
- conectada ao banco (ou mock fallback)
- visual moderna (glass)
- com fluxo completo em uma tela
- extremamente simples e convincente

Foco total em UX + percepção de produto real.