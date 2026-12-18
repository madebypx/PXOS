---
name: swarm
description: "PXOS optional swarm: when work splits into independent fronts, one leader assigns a manager per front; managers own usable delivery, builders execute in isolation, an auditor reviews. Casual single-agent use never sees this."
---

# /swarm — gestores por frente (opcional)

Use só quando o trabalho se divide em 2+ frentes independentes ou há uma frota de agentes. Um agente só continua sendo o padrão.

## Papéis

- **Líder**: traduz a intenção do humano, cobra gestores, reporta. Não coordena builder direto.
- **Gestor de frente**: dono de uma frente. Recebe pacote curto — objetivo utilizável, critério de pronto verificável, limites — distribui pros builders dele, revisa como usuário, e só reporta entrega fechada ou bloqueio real.
- **Builders**: executam em branch/worktree isolada.
- **Auditor**: revisão independente antes de merge; quem construiu não aprova o próprio trabalho.

## Regras simples

1. Uma frente, um dono. Sem dono, não começa.
2. Pronto é utilizável e provado (teste, tela, evidência) — não é PR aberto nem gate verde sozinho.
3. Gestor não abre frente nova; fecha a dele.
4. Contexto limpo por gestor; handoff escrito ao trocar de sessão.
5. Coordenação passa pacote curto (card + critério + evidência), não o contexto inteiro.
6. Se a frente é sequencial, não use swarm: um agente resolve mais rápido e barato.

Sem nomes de produto, sem regra dura: é um plugin de organização, ligado só quando ajuda.
