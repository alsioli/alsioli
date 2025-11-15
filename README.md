# SQL Server Helper - PHP

Biblioteca reutilizável para trabalhar com SQL Server em PHP usando PDO.

## Requisitos

- PHP 7.4 ou superior
- Extensão PDO habilitada
- Driver SQL Server para PDO (`pdo_sqlsrv`)

## Instalação do Driver SQL Server

### Windows
```bash
# Baixar e instalar Microsoft ODBC Driver for SQL Server
# https://learn.microsoft.com/en-us/sql/connect/odbc/download-odbc-driver-for-sql-server

# Baixar drivers PHP SQL Server
# https://learn.microsoft.com/en-us/sql/connect/php/download-drivers-php-sql-server

# Adicionar no php.ini:
extension=php_pdo_sqlsrv_xx_ts.dll
```

### Linux (Ubuntu/Debian)
```bash
# Instalar driver ODBC
curl https://packages.microsoft.com/keys/microsoft.asc | apt-key add -
curl https://packages.microsoft.com/config/ubuntu/$(lsb_release -rs)/prod.list > /etc/apt/sources.list.d/mssql-release.list
sudo apt-get update
sudo ACCEPT_EULA=Y apt-get install -y msodbcsql17

# Instalar extensões PHP
sudo apt-get install -y php-dev php-pear
sudo pecl install sqlsrv pdo_sqlsrv

# Adicionar no php.ini:
extension=pdo_sqlsrv.so
extension=sqlsrv.so
```

## Funções Disponíveis

### 1. ConectParams
Estabelece conexão com o banco de dados SQL Server.

```php
$db = new SqlServerHelper();
$params = [
    'host' => 'localhost',
    'database' => 'meudb',
    'username' => 'sa',
    'password' => 'senha123',
    'port' => 1433
];
$db->ConectParams($params);
```

### 2. ExecuteNonQuery
Executa comandos SQL que não retornam dados (INSERT, UPDATE, DELETE).

```php
$sql = "INSERT INTO usuarios (nome, email) VALUES (:nome, :email)";
$params = ['nome' => 'João', 'email' => 'joao@email.com'];
$rowsAffected = $db->ExecuteNonQuery($sql, $params);
```

### 3. GetOne
Retorna um único registro do banco de dados.

```php
$sql = "SELECT * FROM usuarios WHERE id = :id";
$usuario = $db->GetOne($sql, ['id' => 1]);
```

### 4. GetMany
Retorna múltiplos registros do banco de dados.

```php
$sql = "SELECT * FROM usuarios WHERE ativo = :ativo";
$usuarios = $db->GetMany($sql, ['ativo' => 1]);
```

### 5. Prepare
Prepara uma query SQL para execução múltipla.

```php
$sql = "INSERT INTO logs (mensagem) VALUES (:msg)";
$stmt = $db->Prepare($sql);
$stmt->execute(['msg' => 'Log 1']);
$stmt->execute(['msg' => 'Log 2']);
```

## Exemplo Completo

```php
<?php
require_once 'SqlServerHelper.php';

// Conectar
$db = new SqlServerHelper('localhost', 'meudb', 'sa', 'senha123');
$db->ConectParams();

// Inserir
$db->ExecuteNonQuery(
    "INSERT INTO usuarios (nome, email) VALUES (:nome, :email)",
    ['nome' => 'João', 'email' => 'joao@email.com']
);

// Buscar um
$usuario = $db->GetOne(
    "SELECT * FROM usuarios WHERE email = :email",
    ['email' => 'joao@email.com']
);
echo $usuario['nome'];

// Buscar vários
$usuarios = $db->GetMany("SELECT * FROM usuarios WHERE ativo = :ativo", ['ativo' => 1]);
foreach ($usuarios as $user) {
    echo $user['nome'] . "\n";
}

// Transação
$db->beginTransaction();
try {
    $db->ExecuteNonQuery("UPDATE usuarios SET ativo = 0 WHERE id = :id", ['id' => 1]);
    $db->commit();
} catch (Exception $e) {
    $db->rollback();
}
```

## Métodos Auxiliares

- `beginTransaction()` - Inicia uma transação
- `commit()` - Confirma a transação
- `rollback()` - Reverte a transação
- `lastInsertId()` - Retorna o último ID inserido
- `close()` - Fecha a conexão (automático no destrutor)
- `getConnection()` - Retorna o objeto PDO

## Segurança

- Todas as queries usam **prepared statements** para prevenir SQL Injection
- Parâmetros são sempre passados separadamente da query
- Erros são registrados via `error_log()` sem expor detalhes sensíveis

## Suporte

Arquivo: `SqlServerHelper.php`
Exemplo de uso: `exemplo_uso.php`