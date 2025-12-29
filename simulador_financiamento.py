# 🏠 B4N – Simulador de Financiamento Imobiliário

Este projeto simula a aprovação de um financiamento imobiliário com base em:
- Valor do imóvel
- Salário do comprador
- Tempo de financiamento

## 📌 Regra utilizada
A prestação mensal não pode ultrapassar **30% do salário**.

## 🚀 Como executar
```bash
python simulador_financiamento.py

print('=' * 60)
print('      🏠 SIMULADOR DE FINANCIAMENTO IMOBILIÁRIO')
print('=' * 60)

casa = float(input('💰 Valor da casa (R$): '))
salario = float(input('👤 Salário do comprador (R$): '))
anos = int(input('📅 Quantos anos de financiamento? '))

print('=' * 60)

meses = anos * 12
prestacao = casa / meses
limite = salario * 0.30

print(f'📌 Valor do imóvel: R$ {casa:,.2f}')
print(f'📆 Prazo: {anos} anos ({meses} meses)')
print(f'💳 Prestação mensal: R$ {prestacao:,.2f}')
print(f'🚦 Limite permitido (30% do salário): R$ {limite:,.2f}')

print('=' * 60)

if prestacao <= limite:
    print('✅ Empréstimo APROVADO!')
    print('🎉 O financiamento pode ser concedido.')
else:
    print('❌ Empréstimo NEGADO!')
    print('⚠️ A prestação ultrapassa 30% do salário.')

print('=' * 60)
