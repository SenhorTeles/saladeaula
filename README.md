# Sala de Aula 3D (Libryon)

Sala de aula 3D multiplayer (Three.js) integrada ao Libryon.

## Recursos
- Login com conta Libryon (/api/auth/login, /api/auth/me)
- Avatares robô em tempo real (posição/rotação) com cor por usuário
- Presença e estado compartilhado via API /api/sala-aula/*
- Admin controla lousa/modos/compartilhamento; alunos andam, sentam e usam Q

## Configuração
Por padrão a API aponta para https://libryon.com.br. Para override:
`html
<script>window.SALA_API_BASE='https://seu-libryon.com.br';</script>
`
ou localStorage.setItem('sala_api_base','https://...').

## Deploy
Projeto estático. Pode ser servido por Nginx (Dockerfile incluso).
