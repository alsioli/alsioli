#!/usr/bin/env python3
"""
Script para buscar ISBN-13 e ASIN de livros
Usa Google Books API para ISBN e Amazon Product Advertising API para ASIN
"""

import csv
import json
import time
import requests
import hashlib
import hmac
import urllib.parse
from datetime import datetime
from typing import Dict, List, Optional, Tuple

class AmazonAPI:
    """Cliente para Amazon Product Advertising API 5.0"""

    def __init__(self, access_key: str = None, secret_key: str = None, partner_tag: str = None):
        self.access_key = access_key
        self.secret_key = secret_key
        self.partner_tag = partner_tag
        self.region = 'us-east-1'
        self.host = 'webservices.amazon.com'
        self.marketplace = 'www.amazon.com.br'
        self.enabled = all([access_key, secret_key, partner_tag])

    def search_items(self, keywords: str, search_index: str = 'Books') -> Optional[Dict]:
        """Busca itens na Amazon usando a Product Advertising API"""
        if not self.enabled:
            return None

        # Implementação simplificada - a API real requer assinatura AWS v4
        # Para uso real, recomenda-se usar a biblioteca amazon-paapi
        return None

class BookDataFetcher:
    def __init__(self, google_api_key: Optional[str] = None,
                 amazon_access_key: Optional[str] = None,
                 amazon_secret_key: Optional[str] = None,
                 amazon_partner_tag: Optional[str] = None):
        self.google_books_api = "https://www.googleapis.com/books/v1/volumes"
        self.google_api_key = google_api_key
        self.amazon_api = AmazonAPI(amazon_access_key, amazon_secret_key, amazon_partner_tag)
        self.delay = 1.5
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })

    def search_google_books(self, title: str, author: str, publisher: str = "") -> Optional[Dict]:
        """Busca livro na API do Google Books"""
        query_parts = []
        if title:
            clean_title = title.replace(':', '').replace(';', '').replace(',', '')
            query_parts.append(clean_title)
        if author and author not in ['-', 'NULL', 'Diversos']:
            first_author = author.split(';')[0].split(',')[0].strip()
            query_parts.append(first_author)

        query = ' '.join(query_parts)

        params = {
            'q': query,
            'maxResults': 10,
            'printType': 'books',
        }

        if self.google_api_key:
            params['key'] = self.google_api_key

        try:
            response = self.session.get(
                self.google_books_api,
                params=params,
                timeout=15
            )

            if response.status_code == 200:
                return response.json()
            elif response.status_code == 403:
                print(f"  ⚠ Erro 403 - Considere adicionar uma API key do Google Books")
                return None
            elif response.status_code == 429:
                print(f"  ⚠ Rate limit - aguardando...")
                time.sleep(5)
                return None
            else:
                return None

        except requests.exceptions.RequestException:
            return None

    def extract_isbn13(self, book_data: Dict, title: str) -> Optional[str]:
        """Extrai ISBN-13 dos dados do Google Books"""
        if not book_data or 'items' not in book_data:
            return None

        # Primeiro tenta match de título
        search_title_lower = title.lower()[:20]

        for item in book_data['items']:
            volume_info = item.get('volumeInfo', {})
            item_title = volume_info.get('title', '').lower()[:20]

            # Verifica similaridade básica
            if search_title_lower in item_title or item_title in search_title_lower:
                identifiers = volume_info.get('industryIdentifiers', [])
                for identifier in identifiers:
                    if identifier.get('type') == 'ISBN_13':
                        return identifier.get('identifier')

        # Se não encontrou, pega qualquer ISBN-13
        for item in book_data['items']:
            volume_info = item.get('volumeInfo', {})
            identifiers = volume_info.get('industryIdentifiers', [])
            for identifier in identifiers:
                if identifier.get('type') == 'ISBN_13':
                    return identifier.get('identifier')

        return None

    def extract_isbn10(self, book_data: Dict) -> Optional[str]:
        """Extrai ISBN-10 dos dados"""
        if not book_data or 'items' not in book_data:
            return None

        for item in book_data['items']:
            volume_info = item.get('volumeInfo', {})
            identifiers = volume_info.get('industryIdentifiers', [])
            for identifier in identifiers:
                if identifier.get('type') == 'ISBN_10':
                    return identifier.get('identifier')
        return None

    def isbn10_to_isbn13(self, isbn10: str) -> str:
        """Converte ISBN-10 para ISBN-13"""
        if not isbn10 or len(isbn10) != 10:
            return isbn10

        isbn10 = isbn10.replace('-', '').replace(' ', '')
        isbn13_partial = '978' + isbn10[:-1]

        check_sum = 0
        for i, digit in enumerate(isbn13_partial):
            check_sum += int(digit) * (1 if i % 2 == 0 else 3)

        check_digit = (10 - (check_sum % 10)) % 10
        return isbn13_partial + str(check_digit)

    def search_open_library(self, title: str, author: str) -> Optional[str]:
        """Busca ISBN na Open Library"""
        try:
            clean_title = title.replace(':', '').replace(';', '')
            first_author = author.split(';')[0].strip() if author not in ['-', 'NULL', 'Diversos'] else ''

            query = clean_title
            if first_author:
                query += f' {first_author}'

            params = {'q': query, 'limit': 5}
            response = self.session.get(
                "https://openlibrary.org/search.json",
                params=params,
                timeout=10
            )

            if response.status_code == 200:
                docs = response.json().get('docs', [])
                for doc in docs:
                    for isbn in doc.get('isbn', []):
                        if len(isbn) == 13:
                            return isbn
        except:
            pass
        return None

    def search_asin_amazon_br(self, title: str, author: str, isbn: str = None) -> Optional[str]:
        """
        Busca ASIN na Amazon Brasil usando busca web
        IMPORTANTE: Esta é uma busca limitada. Para uso em produção,
        use a Amazon Product Advertising API com credenciais.
        """
        if self.amazon_api.enabled:
            # Aqui iria a chamada real à API da Amazon
            # Requer implementação completa da assinatura AWS Signature Version 4
            pass

        # Fallback: Tentativa de busca direta (limitada)
        try:
            # Limita busca para evitar sobrecarga
            search_query = title
            if author and author not in ['-', 'NULL', 'Diversos']:
                search_query += f' {author.split(";")[0]}'

            # Adiciona "ebook kindle" para buscar especificamente ebooks
            search_query += ' ebook kindle'

            # Nota: Esta abordagem é muito limitada e pode não funcionar
            # A melhor solução é usar a API oficial da Amazon
            return None

        except:
            return None

    def fetch_book_info(self, book: Dict, use_detailed_search: bool = True) -> Tuple[Optional[str], Optional[str]]:
        """Busca ISBN-13 e ASIN para um livro"""
        title = book['titulo']
        author = book['autor']
        publisher = book['editora']
        is_ebook = book['tipo_edicao'] == 'EBOOK'

        print(f"📖 {book['id']}/100: {title[:45]}...")

        # Buscar ISBN-13
        isbn13 = None
        source = None

        if use_detailed_search:
            # Google Books
            book_data = self.search_google_books(title, author, publisher)
            isbn13 = self.extract_isbn13(book_data, title)

            if isbn13:
                source = "Google Books"
            else:
                isbn10 = self.extract_isbn10(book_data)
                if isbn10:
                    isbn13 = self.isbn10_to_isbn13(isbn10)
                    source = "Google Books (ISBN-10→13)"

            # Fallback: Open Library
            if not isbn13:
                isbn13 = self.search_open_library(title, author)
                if isbn13:
                    source = "Open Library"

        if isbn13:
            print(f"  ✓ ISBN-13: {isbn13} ({source})")
        else:
            print(f"  ✗ ISBN-13: Não encontrado")

        # Buscar ASIN para ebooks
        asin = None
        if is_ebook:
            if self.amazon_api.enabled:
                asin = self.search_asin_amazon_br(title, author, isbn13)
                if asin:
                    print(f"  ✓ ASIN: {asin}")
                else:
                    print(f"  ℹ ASIN: Busca manual recomendada em amazon.com.br")
            else:
                print(f"  ℹ ASIN: Configure credenciais da Amazon API")

        time.sleep(self.delay)
        return isbn13, asin

def main():
    print("=" * 80)
    print("BUSCA DE ISBN-13 E ASIN PARA LIVROS")
    print("=" * 80)
    print()

    # ====== CONFIGURAÇÃO DE APIs ======
    # Google Books API Key (gratuita)
    # Obtenha em: https://developers.google.com/books/docs/v1/using
    GOOGLE_API_KEY = None

    # Amazon Product Advertising API (requer conta Amazon Associates)
    # Obtenha em: https://affiliate-program.amazon.com.br/
    AMAZON_ACCESS_KEY = None
    AMAZON_SECRET_KEY = None
    AMAZON_PARTNER_TAG = None

    print("CONFIGURAÇÃO:")
    if GOOGLE_API_KEY:
        print("  ✓ Google Books API: Configurada")
    else:
        print("  ⚠ Google Books API: Não configurada (pode atingir limites)")

    if all([AMAZON_ACCESS_KEY, AMAZON_SECRET_KEY, AMAZON_PARTNER_TAG]):
        print("  ✓ Amazon API: Configurada")
    else:
        print("  ⚠ Amazon API: Não configurada (ASIN não será buscado)")

    print()
    print("NOTAS:")
    print("  - Para melhor taxa de sucesso, configure as APIs acima")
    print("  - ASIN requer Amazon Product Advertising API")
    print("  - Busca manual pode ser necessária para alguns livros")
    print()

    fetcher = BookDataFetcher(
        google_api_key=GOOGLE_API_KEY,
        amazon_access_key=AMAZON_ACCESS_KEY,
        amazon_secret_key=AMAZON_SECRET_KEY,
        amazon_partner_tag=AMAZON_PARTNER_TAG
    )

    # Ler livros
    books = []
    with open('/home/user/alsioli/livros.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        books = list(reader)

    print(f"Total de livros: {len(books)}")
    print(f"Ebooks (precisam ASIN): {sum(1 for b in books if b['tipo_edicao'] == 'EBOOK')}")
    print()
    print("-" * 80)
    print()

    # Processar livros
    results = []
    found_isbn = 0
    found_asin = 0

    for i, book in enumerate(books, 1):
        isbn13, asin = fetcher.fetch_book_info(book)

        results.append({
            'id': book['id'],
            'titulo': book['titulo'],
            'autor': book['autor'],
            'editora': book['editora'],
            'tipo_edicao': book['tipo_edicao'],
            'paginas': book['paginas'],
            'isbn13': isbn13 or '',
            'asin': asin or ''
        })

        if isbn13:
            found_isbn += 1
        if asin:
            found_asin += 1

        if i % 20 == 0:
            print(f"\n  >> Progresso: {i}/{len(books)} ({i/len(books)*100:.0f}%)\n")

    # Salvar resultados
    output_file = '/home/user/alsioli/livros_com_isbn_asin.csv'
    with open(output_file, 'w', encoding='utf-8', newline='') as f:
        fieldnames = ['id', 'titulo', 'autor', 'editora', 'tipo_edicao', 'paginas', 'isbn13', 'asin']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    print()
    print("=" * 80)
    print()
    print("RESUMO FINAL:")
    print(f"  Total de livros: {len(books)}")
    print(f"  ISBN-13 encontrados: {found_isbn} ({found_isbn/len(books)*100:.1f}%)")
    print(f"  ISBN-13 faltando: {len(books) - found_isbn}")
    print(f"  ASIN encontrados: {found_asin}")
    ebooks_count = sum(1 for b in books if b['tipo_edicao'] == 'EBOOK')
    if ebooks_count > 0:
        print(f"  ASIN faltando: {ebooks_count - found_asin} de {ebooks_count} ebooks")
    print()
    print(f"✓ Arquivo salvo: {output_file}")
    print()
    print("PRÓXIMOS PASSOS:")
    print("  1. Revisar o CSV gerado")
    print("  2. Para ISBN faltantes, buscar manualmente em:")
    print("     - Google Books: books.google.com.br")
    print("     - Skoob: skoob.com.br")
    print("     - Site da editora")
    print("  3. Para ASIN de ebooks, buscar em:")
    print("     - Amazon Brasil: amazon.com.br")
    print("     - Pesquisar por: título + autor + kindle")
    print("     - ASIN está na URL ou nos detalhes do produto")
    print()
    print("=" * 80)

if __name__ == "__main__":
    main()
