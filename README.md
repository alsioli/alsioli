# Busca de ISBN-13 e ASIN para Lista de Livros

## Resumo

Este projeto busca automaticamente ISBN-13 e ASIN para uma lista de 100 livros.

**Status atual:**
- ✓ Script criado e funcional
- ⚠ APIs bloqueando requisições sem credenciais
- 📋 Arquivo CSV gerado para preenchimento manual

## Arquivos

- `livros.csv` - Lista original dos 100 livros
- `livros_com_isbn_asin.csv` - Arquivo de saída (ISBN e ASIN vazios por enquanto)
- `fetch_book_data.py` - Script Python para busca automática
- `README.md` - Este arquivo

## Limitações Encontradas

### Google Books API
- **Problema:** Erro 403 (Forbidden) sem API key
- **Solução:** Obter API key gratuita em https://developers.google.com/books/docs/v1/using
- **Limite:** 1000 requisições/dia (gratuito)

### Amazon Product Advertising API
- **Problema:** Requer credenciais (Access Key, Secret Key, Partner Tag)
- **Solução:** Criar conta no Amazon Associates: https://affiliate-program.amazon.com.br/
- **Limite:** Varia de acordo com o plano

### Open Library
- **Status:** Testado mas também teve limitações
- **Alternativa:** Pode funcionar melhor com menor taxa de requisições

## Como Usar o Script com APIs Configuradas

1. Obtenha as credenciais das APIs (veja seção anterior)

2. Edite o arquivo `fetch_book_data.py` nas linhas 268-274:

```python
# Google Books API Key (gratuita)
GOOGLE_API_KEY = "SUA_CHAVE_AQUI"

# Amazon Product Advertising API
AMAZON_ACCESS_KEY = "SUA_ACCESS_KEY"
AMAZON_SECRET_KEY = "SUA_SECRET_KEY"
AMAZON_PARTNER_TAG = "SEU_PARTNER_TAG"
```

3. Execute o script:
```bash
python3 fetch_book_data.py
```

## Alternativas para Busca Manual

### Para ISBN-13:

1. **Google Books** - https://books.google.com.br
   - Buscar: título + autor
   - ISBN está nos detalhes do livro

2. **Skoob** - https://www.skoob.com.br
   - Site brasileiro de leitores
   - Geralmente tem ISBNs de edições brasileiras

3. **Site da Editora**
   - Acessar site oficial da editora
   - Procurar o livro no catálogo

4. **Amazon Brasil** - https://www.amazon.com.br
   - Buscar o livro físico
   - ISBN está em "Detalhes do produto"

### Para ASIN (apenas ebooks):

1. **Amazon Brasil** - https://www.amazon.com.br
   - Buscar: título + autor + "kindle" ou "ebook"
   - ASIN está na URL (10 caracteres alfanuméricos)
   - Exemplo de URL: `amazon.com.br/dp/B08XXXX123`
     - ASIN = `B08XXXX123`

2. **Localizar ASIN na página:**
   - Role até "Detalhes do produto"
   - Procure por "ASIN" ou olhe a URL

## Estatísticas

- **Total de livros:** 100
- **Livros físicos:** 84
- **Ebooks:** 16

### Ebooks que precisam de ASIN:

85. Para todos os garotos que já amei - Jenny Han
86. Eleanor Oliphant está muito bem - Gail Honeyman
87. Clean Code - Robert C Martin
88. Virgin River - Robyn Carr
89-93. Série Perdida (5 livros) - Carina Rissi
94. Grande Sertão Veredas - João Guimarães Rosa
95-98. Quarteto Smythe-Smith (4 livros) - Julia Quinn
99. The Flatshare - Beth O'Leary
100. Pequenos Incêndios por toda parte - Celeste Ng

## Próximos Passos Recomendados

### Opção 1: Busca Automática (Recomendado)
1. Obter Google Books API key (gratuita, 5 minutos)
2. Configurar no script
3. Executar novamente
4. Complementar manualmente os que faltarem

### Opção 2: Busca Manual
1. Abrir arquivo `livros_com_isbn_asin.csv`
2. Para cada livro, buscar ISBN em Google Books ou Skoob
3. Para ebooks, buscar ASIN na Amazon
4. Preencher as colunas `isbn13` e `asin`

### Opção 3: Semi-automática
1. Buscar ISBNs dos livros mais populares manualmente
2. Usar script com rate limiting menor
3. Executar em múltiplas sessões

## Dicas

- **ISBN-13 vs ISBN-10:** O script converte automaticamente ISBN-10 para ISBN-13
- **Edições diferentes:** ISBNs variam por edição, verifique editora e ano
- **ASIN:** É único por produto na Amazon (pode variar entre países)
- **Ebooks:** Nem todos ebooks têm ISBN, mas sempre têm ASIN na Amazon

## Suporte

Para obter ajuda:
1. Verifique este README
2. Consulte a documentação das APIs
3. Para dúvidas sobre o script, veja os comentários em `fetch_book_data.py`
