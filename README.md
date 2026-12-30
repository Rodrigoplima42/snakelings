<p align="center">
  <img src="logo.svg" alt="snakelings" width="520">
</p>

100 exercícios curtos para aprender o básico de Python. Cada um é um programa
quebrado ou incompleto: você conserta, salva e vê o resultado na hora. É irmão
do javalings, do cpplings, do sharplings e do gopherlings.

> [!IMPORTANT]
> - **Tudo aqui foi gerado por IA:** o código, os exercícios, as soluções, as
>   dicas, a teoria, a logo e este texto, com o Claude Code, da Anthropic. Pode
>   haver erros.
> - **Só funciona em Linux.**
> - **Inspirado no [rustlings](https://github.com/rust-lang/rustlings)**, os
>   exercícios de Rust que deram origem à ideia. Este projeto não é oficial nem
>   tem ligação com ele.

Precisa do Python 3.12 ou mais novo, que já vem na maioria das distribuições.
Não há mais nada para instalar.

**Para ler ou imprimir:** a teoria deste curso também está em uma [apostila em PDF](https://github.com/Rodrigoplima42/buglings-curse/blob/main/pdf/apostila-python.pdf), com desenhos. A numeração é a mesma dos exercícios.

## Como usar

```sh
git clone https://github.com/Rodrigoplima42/snakelings.git
cd snakelings
./snakelings
```

Deixe o programa aberto em um terminal e edite, no seu editor, o arquivo que
ele indicar dentro de `exercicios/`. A cada vez que você salva, ele roda de
novo.

A pasta `exercicios/` é criada na primeira vez que você roda. Ela e o seu
progresso ficam só no seu computador: o git ignora os dois.

| Tecla | O que faz |
|-------|-----------|
| `d` | **Dica.** Explica em português o erro atual e mostra uma dica. Aperte de novo para a próxima, cada vez mais direta |
| `e` | **Teoria.** Explica o que está por trás do exercício, com outro exemplo e os enganos mais comuns. Aperte de novo para voltar |
| `n` | Vai para o próximo, depois que o exercício passa |
| `p` | Pula o exercício e deixa para depois |
| `l` | Mostra o progresso e permite ir para qualquer exercício |
| `r` | Recomeça o exercício do zero (pede confirmação) |
| `t` | Reseta tudo: devolve todos os exercícios ao original e zera o progresso (pede para digitar `sim`) |
| `s` | Sai. O progresso fica salvo |

Também há comandos avulsos, como `./snakelings rodar 12`, `./snakelings dica 12`
e `./snakelings teoria 12`. Veja todos com `./snakelings ajuda`.

Abra no editor a pasta `snakelings`, e não um arquivo solto: é assim que ele
encontra o `teste.py`. Para rodar um exercício sem o snakelings, diga ao Python
onde esse arquivo está:

```sh
PYTHONPATH=. python3 exercicios/02_variaveis/ex008_tipos.py
```

## O que ele reprova além do normal

O Python só avisa sobre alguns enganos e segue em frente, como `is` no lugar de
`==` ou uma barra invertida que não forma código nenhum. Aqui, eles contam como
erro.

## Temas

| Exercícios | Tema |
|-----------|------|
| 1 a 5 | Primeiros passos |
| 6 a 13 | Variáveis e tipos |
| 14 a 21 | Operadores |
| 22 a 30 | Condicionais |
| 31 a 38 | Laços |
| 39 a 49 | Funções |
| 50 a 58 | Textos e leitura do teclado |
| 59 a 69 | Listas e tuplas |
| 70 a 75 | Dicionários e conjuntos |
| 76 a 86 | Classes e objetos |
| 87 a 92 | Exceções |
| 93 a 95 | Módulos, arquivos e JSON |
| 96 a 99 | `lambda`, geradores e decoradores |
| 100 | Desafio final |

## Como mexer no conteúdo

- `conteudo/originais`: os exercícios como o aluno os recebe. São copiados para
  `exercicios/`, e só o que ainda não existe lá é copiado.
- `conteudo/solucoes`: uma solução para cada exercício.
- `conteudo/dicas`: as dicas, da mais leve à mais direta, separadas por `~`.
- `conteudo/teoria`: a teoria de cada exercício. A primeira linha é o título, e as
  linhas recuadas com 4 espaços são código.
- `teste.py`: a verificação que os exercícios usam.
- `src/vigia.py`: roda o exercício e anota a exceção que o derrubou.
- `src/explicador.py`: a explicação de cada erro.
- `src/realce.py`: as cores dos exemplos de código da teoria.
- `logo.svg` e `icone.svg`: a logo, com e sem o nome.

A ordem é a do nome dos arquivos. No cabeçalho de um exercício, o bloco
`# Saída esperada:` é comparado com o que o programa imprime, e o bloco
`# Entrada do programa:` é o que ele recebe como se fosse digitado.

Depois de mudar algo, rode `./snakelings validar`, ou
`./snakelings validar 12 13` para conferir só alguns: ele confere se todo
original falha, se toda solução passa, se todo erro tem explicação e se nenhuma
teoria está faltando.

## Licença

[MIT](LICENSE). Você pode usar, modificar e distribuir à vontade, mantendo o aviso
da licença. O projeto é entregue como está, sem nenhuma garantia, e o autor não
se responsabiliza por problemas causados pelo uso.
