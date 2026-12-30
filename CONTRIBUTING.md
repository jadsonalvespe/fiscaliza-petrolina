# Como contribuir com o Fiscaliza Petrolina

Obrigado pelo interesse em ajudar a traduzir os atos oficiais de Petrolina/PE
para linguagem simples. Toda contribuição é bem-vinda: correção de texto,
melhoria de código, teste novo ou sugestão de funcionalidade.

## Antes de começar

- O projeto usa apenas a biblioteca padrão do Python (3.10+), sem
  dependências externas. Mantenha assim: nada de instalar pacotes novos sem
  discutir antes numa issue.
- Nunca coloque senhas, chaves ou tokens no código. Chaves de API são lidas
  de variáveis de ambiente (por exemplo, `GEMINI_API_KEY`).

## Passo a passo

1. Faça um fork do repositório e clone o seu fork.
2. Crie uma branch com um nome curto e descritivo:
   `git checkout -b corrige-nome-da-coisa`
3. Faça a alteração e rode os testes:
   `python -m unittest discover -s tests`
4. Commit com uma mensagem clara, no imperativo:
   `git commit -m "Corrige nome da coisa no relatório"`
5. Envie a branch e abra um pull request para a branch `main`.

## Pull request

- Título curto dizendo o que muda (ex.: "Adiciona teste para o resumo de contratos").
- Na descrição, explique **o que** mudou, **por quê** e **como testar**.
- Um assunto por pull request: mudanças pequenas são revisadas mais rápido.

## Dúvidas

Abra uma issue no repositório. Respostas em português simples, como o
projeto inteiro.
