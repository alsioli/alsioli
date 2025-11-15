# Sistema de Rotas PHP Reutilizável

Sistema simples e direto de rotas para aplicações PHP.

## Arquivos

- **Router.php** - Classe principal do roteador
- **routes.php** - Definição das rotas
- **index.php** - Ponto de entrada da aplicação
- **.htaccess** - Configuração para URLs amigáveis (Apache)

## Como Usar

### 1. Definir Rotas (routes.php)

```php
$router = new Router();

// Rota GET simples
$router->get('/', function() {
    echo "Página inicial";
});

// Rota com parâmetro
$router->get('/usuario/{id}', function($id) {
    echo "Usuário: " . $id;
});

// Rota POST
$router->post('/usuario', function() {
    echo "Criar usuário";
});
```

### 2. Métodos Disponíveis

- `get($path, $callback)` - Rota GET
- `post($path, $callback)` - Rota POST
- `put($path, $callback)` - Rota PUT
- `delete($path, $callback)` - Rota DELETE

### 3. Parâmetros nas Rotas

Use `{nome}` para capturar parâmetros:

```php
$router->get('/post/{categoria}/{slug}', function($categoria, $slug) {
    echo "Categoria: $categoria, Post: $slug";
});
```

### 4. Executar

O `index.php` já está configurado. Basta acessar sua aplicação pelo navegador.

## Requisitos

- PHP 7.0+
- Apache com mod_rewrite (ou configurar servidor equivalente)

## Exemplo de URLs

- `/` - Página inicial
- `/sobre` - Página sobre
- `/usuario/123` - Perfil do usuário 123
- `/post/php/rotas-simples` - Post na categoria PHP