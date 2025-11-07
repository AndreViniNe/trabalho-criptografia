# Trabalho de Criptografia: Protocolo Diffie-Hellman

Este projeto demonstra a implementação do protocolo de troca de chaves Diffie-Hellman em Python.

## 1. O que é o Diffie-Hellman?

O Diffie-Hellman (DH) é um **protocolo de troca de chaves** criptográficas, e não um algoritmo de criptografia em si. Ele foi um dos primeiros exemplos práticos de criptografia de chave pública, publicado em 1976 por Whitfield Diffie e Martin Hellman.

**Objetivo:** Permitir que duas partes (ex: Alice e Bob) estabeleçam um **segredo compartilhado** (uma chave) através de um canal de comunicação inseguro (onde um "atacante" Eve pode estar ouvindo).

Esse segredo compartilhado pode então ser usado como chave para um algoritmo de **criptografia simétrica** (como AES ou ChaCha20), que é muito mais rápido para criptografar grandes volumes de dados.

## 2. Como Funciona (A Matemática)

O protocolo baseia-se na dificuldade computacional de se calcular logaritmos discretos.

O processo ocorre em 5 etapas:

### Etapa 1: Parâmetros Públicos
Alice e Bob concordam (publicamente) em dois números:
* `p`: Um número primo muito grande.
* `g`: Um gerador (ou base), que é um número inteiro.

**Importante:** O atacante Eve pode ver `p` e `g`. Não há problema.

### Etapa 2: Segredos Privados
Cada parte gera um número secreto privado, que NUNCA é compartilhado.
* Alice escolhe um número secreto `a`.
* Bob escolhe um número secreto `b`.

**Importante:** Eve NUNCA deve descobrir `a` ou `b`.

### Etapa 3: Cálculo das Chaves Públicas
Usando os números públicos (`p`, `g`) e seus segredos privados (`a`, `b`), eles calculam suas chaves públicas:
* Alice calcula sua chave pública `A`: $A = (g^a) \mod p$
* Bob calcula sua chave pública `B`: $B = (g^b) \mod p$

### Etapa 4: Troca das Chaves Públicas
Alice envia sua chave pública `A` para Bob, e Bob envia sua chave pública `B` para Alice.
* Alice agora tem: `a` (privado) e `B` (público de Bob).
* Bob agora tem: `b` (privado) e `A` (público de Alice).
* Eve (o atacante) agora vê: `p`, `g`, `A`, e `B`.

### Etapa 5: O Segredo Compartilhado
Agora, ambos podem calcular o mesmo segredo compartilhado, sem nunca tê-lo enviado pelo canal:

* Alice calcula o segredo `S`: $S = (B^a) \mod p$
* Bob calcula o segredo `S`: $S = (A^b) \mod p$

Matematicamente, ambos os resultados são idênticos:
$S = (g^b)^a \mod p = (g^a)^b \mod p = g^{ab} \mod p$

## 3. Segurança

A segurança do Diffie-Hellman reside no fato de que é muito fácil calcular $A = (g^a) \mod p$ (exponenciação), mas é **extremamente difícil** descobrir o `a` (o logaritmo discreto) conhecendo apenas `g`, `A`, e `p`, especialmente quando `p` é um número primo com centenas de dígitos.

O atacante Eve conhece `p`, `g`, `A` e `B`, mas não consegue calcular `S` porque, para isso, ela precisaria de `a` ou `b`.

> **Nota:** O Diffie-Hellman "puro", como implementado aqui, é vulnerável a ataques "Man-in-the-Middle" (MitM). Em implementações reais (como em HTTPS/TLS), ele é usado em conjunto com certificados digitais para autenticar a identidade de Alice e Bob, prevenindo esse tipo de ataque.

## 4. Executando o Código (`diffie_hellman.py`)

Este script simula o protocolo com números pequenos para fins didáticos.

### Pré-requisitos
* Python 3.x

### Como Executar
1.  Salve o código com o nome `diffie_hellman.py`.
2.  Abra um terminal ou prompt de comando.
3.  Navegue até o diretório onde você salvou o arquivo.
4.  Execute o script:
    ```bash
    python diffie_hellman.py
    ```

### O que o Script Faz
1.  Ele define os parâmetros públicos `p = 23` e `g = 5`.
2.  **Lado de Alice:** Pede para você inserir o número secreto de Alice (`a`).
3.  Ele calcula e mostra a chave pública de Alice (`A`) e "envia" para Bob.
4.  **Lado de Bob:** Pede para você inserir o número secreto de Bob (`b`).
5.  Ele calcula e mostra a chave pública de Bob (`B`) e "envia" para Alice.
6.  **Cálculo do Segredo:** Ele mostra Alice usando a chave de Bob (`B`) para calcular o segredo, e Bob usando a chave de Alice (`A`) para calcular o mesmo segredo.
7.  **Verificação:** Confirma que ambos os números são idênticos.
8.  **Visão do Atacante:** Mostra quais informações um atacante teria visto passando pelo canal.

### Exemplo de Execução
Tente executar o script com os seguintes valores para testar:
* Segredo de Alice (a): `6`
* Segredo de Bob (b): `15`

O script mostrará que:
* Alice calcula $A = (5^6) \mod 23 = 8$
* Bob calcula $B = (5^{15}) \mod 23 = 19$
* Alice calcula o segredo $S = (19^6) \mod 23 = 2$
* Bob calcula o segredo $S = (8^{15}) \mod 23 = 2$
* O segredo compartilhado é **2**.