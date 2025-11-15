<?php

require_once 'Router.php';

$router = new Router();

// Rota principal
$router->get('/', function() {
    echo "Bem-vindo à página inicial!";
});

// Rota sobre
$router->get('/sobre', function() {
    echo "Página Sobre";
});

// Rota com parâmetro
$router->get('/usuario/{id}', function($id) {
    echo "Perfil do usuário: " . htmlspecialchars($id);
});

// Rota POST para criar usuário
$router->post('/usuario', function() {
    echo "Usuário criado com sucesso!";
});

// Rota PUT para atualizar
$router->put('/usuario/{id}', function($id) {
    echo "Usuário " . htmlspecialchars($id) . " atualizado!";
});

// Rota DELETE para deletar
$router->delete('/usuario/{id}', function($id) {
    echo "Usuário " . htmlspecialchars($id) . " deletado!";
});

// Rota com múltiplos parâmetros
$router->get('/post/{categoria}/{slug}', function($categoria, $slug) {
    echo "Categoria: " . htmlspecialchars($categoria) . "<br>";
    echo "Post: " . htmlspecialchars($slug);
});

return $router;
