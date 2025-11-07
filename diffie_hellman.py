# Nome do arquivo: diffie_hellman.py

print("----------------------------------------------------")
print("Simulação do Protocolo de Troca de Chaves Diffie-Hellman")
print("----------------------------------------------------")

# --- 1. Acordo dos Parâmetros Públicos ---
# p: Um número primo grande.
# g: Um gerador (ou base), que é uma raiz primitiva módulo p.
#
# Estes valores são PÚBLICOS e conhecidos por todos (Alice, Bob e o atacante).
# Usamos números pequenos aqui APENAS para fins de demonstração.
# Em um cenário real, 'p' teria centenas de dígitos.

p = 23
g = 5

print(f"Parâmetros Públicos (conhecidos por todos):")
print(f"  Primo (p): {p}")
print(f"  Gerador (g): {g}")
print("----------------------------------------------------")

# --- 2. Lado de Alice ---
print("LADO DE ALICE:")
# Alice escolhe seu número SECRETO 'a'
# (Em um cenário real, seria um número aleatório muito grande)
try:
    a = int(input("  Alice, escolha seu número secreto (a): "))
except ValueError:
    print("Entrada inválida. Usando a=6 como padrão.")
    a = 6

# Alice calcula sua chave pública 'A'
# A = (g^a) % p
# A função pow(base, exp, mod) é a forma eficiente de calcular (base^exp) % mod
A = pow(g, a, p)

print(f"\n  Alice calcula sua chave pública (A = g^a % p):")
print(f"  A = ({g}^{a}) % {p} = {A}")
print(f"\n  >>> Alice 'envia' sua chave pública (A = {A}) para Bob.")
print("----------------------------------------------------")

# --- 3. Lado de Bob ---
print("LADO de BOB:")
# Bob escolhe seu número SECRETO 'b'
try:
    b = int(input("  Bob, escolha seu número secreto (b): "))
except ValueError:
    print("Entrada inválida. Usando b=15 como padrão.")
    b = 15

# Bob calcula sua chave pública 'B'
# B = (g^b) % p
B = pow(g, b, p)

print(f"\n  Bob calcula sua chave pública (B = g^b % p):")
print(f"  B = ({g}^{b}) % {p} = {B}")
print(f"\n  >>> Bob 'envia' sua chave pública (B = {B}) para Alice.")
print("----------------------------------------------------")

# --- 4. Geração do Segredo Compartilhado ---
# Agora, Alice e Bob podem calcular o segredo compartilhado de forma independente.

print("GERAÇÃO DO SEGREDO COMPARTILHADO:")

# Alice calcula o segredo usando a chave pública de Bob (B)
# S_A = (B^a) % p
secret_A = pow(B, a, p)
print(f"\n  Alice calcula o segredo (S_A = B^a % p):")
print(f"  S_A = ({B}^{a}) % {p} = {secret_A}")

# Bob calcula o segredo usando a chave pública de Alice (A)
# S_B = (A^b) % p
secret_B = pow(A, b, p)
print(f"\n  Bob calcula o segredo (S_B = A^b % p):")
print(f"  S_B = ({A}^{b}) % {p} = {secret_B}")

print("----------------------------------------------------")

# --- 5. Verificação ---
print("VERIFICAÇÃO:")
if secret_A == secret_B:
    print(f"✨ SUCESSO! O segredo compartilhado é: {secret_A}")
    print("   Alice e Bob agora podem usar este número para criptografia simétrica.")
else:
    print("❌ FALHA! Os segredos não são iguais.")

print("----------------------------------------------------")
print("\nO que um atacante (Eve) veria no canal?")
print(f"  p = {p} (Primo público)")
print(f"  g = {g} (Gerador público)")
print(f"  A = {A} (Chave pública de Alice)")
print(f"  B = {B} (Chave pública de Bob)")
print("\nPara descobrir o segredo, Eve teria que encontrar 'a' ou 'b'.")
print(f"Isso é chamado de Problema do Logaritmo Discreto (difícil de resolver com números grandes).")
print("----------------------------------------------------")