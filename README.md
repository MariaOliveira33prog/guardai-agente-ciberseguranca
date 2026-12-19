# GuardAI — Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades \- Maria Clara Santos  de Oliveira

## O que fiz:

Esse é o terceiro e último desafio da trilha de cibersegurança. A ideia aqui foi pegar o DIO Agent (rodado com o Hermes) e especializar ele pra agir como um mentor de cibersegurança, que não sai respondendo direto quando encontra uma falha — ele entende o contexto, avalia impacto, probabilidade e severidade, e só depois orienta a correção. Exatamente como um profissional de segurança faria.

## A especialização que eu escolhi:

Transformei o agente num **mentor de AppSec (segurança de aplicações)**. Escolhi essa especialização porque é algo bem prático: o agente analisa código em busca de vulnerabilidades, mas em vez de só cuspir a correção pronta, ele segue um raciocínio parecido com o de um analista de segurança de verdade: olha o contexto, mede o risco e só depois sugere a solução.

## Como eu testei?

Criei um arquivo `app.py` com uma falha proposital de **SQL Injection**: um login que monta a consulta SQL juntando direto o que a pessoa digita, sem nenhum tratamento. Pedi pro agente (já como especialista em AppSec) analisar o código, e ele:

- Encontrou a falha certinho, explicando onde estava o problema;  
- Explicou como ela poderia ser explorada (digitando algo tipo `' OR '1'='1` no campo de login);  
- Citou a técnica correspondente do MITRE ATT\&CK, e foi honesto dizendo que ela não se encaixava 100% nesse cenário específico (porque era um teste local, não um servidor exposto);  
- Corrigiu o código, trocando a concatenação por consulta parametrizada;  
- Ainda notou sozinho outro problema (senha salva em texto puro) e corrigiu também, quando eu pedi.

Depois da correção, pedi uma nova análise pra validar, e o agente confirmou: login válido continuou funcionando normalmente, e a tentativa de SQL Injection foi rejeitada.

## Arquivos que criei e alterei:&nbsp;

- `skills/vulnerability-analysis/SKILL.md` — o roteiro que o agente segue ao analisar uma vulnerabilidade (entender contexto, avaliar impacto/probabilidade/severidade, relacionar com MITRE ATT\&CK, só depois corrigir).  
- `skills/vulnerability-analysis/README.md` — explicação da skill em linguagem simples, pra quem for ler o repositório.  
- `agent/knowledge/security-basics.md` — conceitos base que o agente usa: o que é vulnerabilidade, ameaça e risco, a tríade confidencialidade/integridade/disponibilidade, e boas práticas de segurança.  
- `agent/persona.md` — adicionei um trecho dizendo que, quando o assunto for segurança, o agente deve agir como mentor, sem responder direto.  
- `AGENTS.md` — adicionei uma linha na tabela de skills, pra ele saber quando usar a skill de análise de vulnerabilidades.  
- `agent/app.py` — o código de teste com a falha de SQL Injection (e depois corrigido).

## Como rodar o agente?

1. Instale o Hermes seguindo a documentação oficial.  
2. Clone esse repositório.  
3. Abra um terminal **dentro da pasta do projeto** (o Hermes só enxerga os arquivos se for executado de dentro dela).  
4. Rode `hermes` e comece a conversar com o agente.  
5. Para testar a especialização, descreva um cenário de segurança, veja se ele pergunta o contexto antes de sugerir qualquer coisa, em vez de mandar um comando de cara.

## Minha melhoria escolhida:

Além de criar a skill pedida, testei o agente com um cenário além do código (um servidor Ubuntu de laboratório exposto na internet). Ele não saiu sugerindo comando nenhum: montou uma lista de prioridades (painel web, SSH, firewall, atualizações, credenciais, monitoramento) e só no final pediu mais detalhes específicos antes de sugerir qualquer teste, deixando claro que evitaria testes intrusivos sem mais contexto.

## Considerações finais:

Esse desafio foi bem diferente dos anteriores a ideia foi ensinar o próprio agente a pensar como alguém de segurança pensaria. Achei interessante ver que isso não precisa de nenhum modelo treinado — é tudo baseado no que está escrito nos arquivos de skill, conhecimento e persona, em markdown, sem nada complicado.