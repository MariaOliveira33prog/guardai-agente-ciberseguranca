# Conceitos Básicos de Segurança

## Vulnerabilidade, Ameaça e Risco
- **Vulnerabilidade**: uma falha ou fraqueza em um sistema que pode ser explorada (ex: código que aceita entrada sem validar).
- **Ameaça**: algo ou alguém que pode explorar uma vulnerabilidade (ex: um atacante, um malware).
- **Risco**: a combinação entre a chance de uma ameaça explorar uma vulnerabilidade e o impacto que isso causaria.

## A Tríade CIA
- **Confidencialidade**: garantir que só quem tem permissão acesse a informação.
- **Integridade**: garantir que a informação não seja alterada sem autorização.
- **Disponibilidade**: garantir que o sistema/informação esteja acessível para quem precisa, quando precisa.

## Boas Práticas
- Nunca confiar em entrada do usuário sem validar (causa raiz de falhas como SQL Injection).
- Usar consultas parametrizadas em vez de concatenar strings em comandos SQL.
- Armazenar senhas com hash, nunca em texto puro.
- Seguir o princípio do menor privilégio (dar só o acesso necessário).
- Manter sistemas e dependências atualizados.
- Analisar o contexto antes de agir: nem toda falha tem a mesma gravidade em todo ambiente.
