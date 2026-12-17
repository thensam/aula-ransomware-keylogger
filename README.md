# Desafio DIO + Santander - Cibersegurança: Ransomware e Keylogger (Simulação Educacional)

## Sobre o desafio

Repositório referente ao desafio de projeto da trilha de Cibersegurança do Santander, em parceria com a DIO, sobre o funcionamento de ransomware e keylogger. O desafio é flexível: permite tanto implementar os exemplos completos quanto documentar em detalhes os estudos, reflexões e aprendizados. O foco deste documento é demonstrar entendimento do tema e compartilhar a jornada de aprendizado.

## Aviso ético

Testes realizados apenas em arquivos próprios, em ambiente controlado, com finalidade exclusivamente educacional. Nada aqui deve ser usado contra terceiros sem autorização.

## Objetivos de aprendizagem

- Compreender o funcionamento geral de ransomware e keyloggers.
- Identificar quais vulnerabilidades técnicas e falhas humanas esses malwares costumam explorar.
- Refletir sobre estratégias de defesa e prevenção contra esse tipo de ameaça.
- Documentar o processo de estudo e usar o GitHub como portfólio técnico.

## O que foi estudado / implementado

> _Descreva aqui com suas próprias palavras: você implementou os scripts completos, adaptou algo, criou um cenário próprio, ou focou em documentar e refletir? O que testou e o que observou no processo?_

## Como funciona um ransomware (conceito)

De forma geral, um ransomware varre um conjunto de arquivos, criptografa o conteúdo com uma chave que só o atacante possui, tornando os dados inacessíveis até que a vítima atenda a uma exigência (geralmente pagamento) para recuperar a chave. A "mensagem de resgate" é o que comunica essa exigência à vítima.

## Como funciona um keylogger (conceito)

Um keylogger registra as teclas pressionadas pelo usuário, normalmente com o objetivo de capturar informações sensíveis como senhas. Implementações simples costumam gravar essas teclas em um arquivo de log local.

## Reflexão: defesa e prevenção

Prevenção técnica:
- Antivírus/EDR atualizados, capazes de identificar comportamentos suspeitos (ex: criptografia em massa de arquivos), não só assinaturas conhecidas.
- Backups regulares (regra 3-2-1: 3 cópias, 2 mídias diferentes, 1 fora do local/offline) — a defesa mais eficaz contra ransomware, pois neutraliza o "sequestro" dos dados.
- Firewall e segmentação de rede, reduzindo a superfície de ataque e o movimento lateral de uma ameaça.
- Sandboxing: executar arquivos e anexos suspeitos em ambiente isolado antes de permitir sua execução no sistema real.
- Gestão de patches: manter sistema operacional e aplicativos atualizados fecha vulnerabilidades conhecidas.
- Autenticação multifator (MFA), reduzindo o impacto de credenciais capturadas por um keylogger.
- Princípio do menor privilégio, limitando o alcance de um malware que consiga executar.
- Monitoramento e logs centralizados para detectar padrões anômalos rapidamente.

Prevenção comportamental:
- Conscientização do usuário — boa parte dos ataques reais começa com phishing ou engenharia social.
- Cuidado com anexos e links de remetentes desconhecidos ou suspeitos.
- Baixar software apenas de fontes oficiais.

Resposta a incidentes:
- Ter um plano documentado (isolar a máquina afetada, não pagar resgate, acionar backups, notificar os responsáveis).
- Registrar e comunicar o incidente às autoridades competentes quando aplicável.
