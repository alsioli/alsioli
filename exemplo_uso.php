<?php

/**
 * Exemplo de uso da classe SqlServerHelper
 */

require_once 'SqlServerHelper.php';

// ============================================
// 1. CONECTAR AO BANCO DE DADOS
// ============================================

// Método 1: Passar parâmetros no construtor
$db = new SqlServerHelper('localhost', 'meudb', 'sa', 'senha123', 1433);
$db->ConectParams();

// Método 2: Usar array de parâmetros
$db2 = new SqlServerHelper();
$params = [
    'host' => 'localhost',
    'database' => 'meudb',
    'username' => 'sa',
    'password' => 'senha123',
    'port' => 1433
];
$db2->ConectParams($params);

// ============================================
// 2. EXECUTAR COMANDOS SEM RETORNO (ExecuteNonQuery)
// ============================================

// INSERT
$sqlInsert = "INSERT INTO usuarios (nome, email, idade) VALUES (:nome, :email, :idade)";
$paramsInsert = [
    'nome' => 'João Silva',
    'email' => 'joao@email.com',
    'idade' => 30
];
$rowsAffected = $db->ExecuteNonQuery($sqlInsert, $paramsInsert);

if ($rowsAffected !== false) {
    echo "Registro inserido! Linhas afetadas: $rowsAffected\n";
    $lastId = $db->lastInsertId();
    echo "Último ID inserido: $lastId\n";
}

// UPDATE
$sqlUpdate = "UPDATE usuarios SET idade = :idade WHERE email = :email";
$paramsUpdate = [
    'idade' => 31,
    'email' => 'joao@email.com'
];
$rowsAffected = $db->ExecuteNonQuery($sqlUpdate, $paramsUpdate);
echo "Registros atualizados: $rowsAffected\n";

// DELETE
$sqlDelete = "DELETE FROM usuarios WHERE id = :id";
$paramsDelete = ['id' => 5];
$rowsAffected = $db->ExecuteNonQuery($sqlDelete, $paramsDelete);
echo "Registros deletados: $rowsAffected\n";

// ============================================
// 3. BUSCAR UM ÚNICO REGISTRO (GetOne)
// ============================================

$sqlGetOne = "SELECT * FROM usuarios WHERE id = :id";
$paramsGetOne = ['id' => 1];
$usuario = $db->GetOne($sqlGetOne, $paramsGetOne);

if ($usuario !== false) {
    echo "Usuário encontrado:\n";
    echo "Nome: " . $usuario['nome'] . "\n";
    echo "Email: " . $usuario['email'] . "\n";
    echo "Idade: " . $usuario['idade'] . "\n";
} else {
    echo "Usuário não encontrado\n";
}

// ============================================
// 4. BUSCAR MÚLTIPLOS REGISTROS (GetMany)
// ============================================

$sqlGetMany = "SELECT * FROM usuarios WHERE idade > :idade ORDER BY nome";
$paramsGetMany = ['idade' => 18];
$usuarios = $db->GetMany($sqlGetMany, $paramsGetMany);

if ($usuarios !== false && count($usuarios) > 0) {
    echo "Total de usuários encontrados: " . count($usuarios) . "\n";
    foreach ($usuarios as $user) {
        echo "- {$user['nome']} ({$user['email']}) - {$user['idade']} anos\n";
    }
} else {
    echo "Nenhum usuário encontrado\n";
}

// Buscar todos os registros sem parâmetros
$todosUsuarios = $db->GetMany("SELECT * FROM usuarios");

// ============================================
// 5. USAR PREPARED STATEMENTS (Prepare)
// ============================================

$sqlPrepare = "INSERT INTO logs (mensagem, tipo, data_hora) VALUES (:msg, :tipo, GETDATE())";
$stmt = $db->Prepare($sqlPrepare);

if ($stmt !== false) {
    // Executar múltiplas vezes com diferentes parâmetros
    $stmt->execute(['msg' => 'Login realizado', 'tipo' => 'INFO']);
    $stmt->execute(['msg' => 'Erro ao processar', 'tipo' => 'ERROR']);
    $stmt->execute(['msg' => 'Dados atualizados', 'tipo' => 'INFO']);
    echo "Logs inseridos com sucesso!\n";
}

// ============================================
// 6. USAR TRANSAÇÕES
// ============================================

try {
    $db->beginTransaction();

    // Inserir usuário
    $sqlUser = "INSERT INTO usuarios (nome, email, idade) VALUES (:nome, :email, :idade)";
    $db->ExecuteNonQuery($sqlUser, [
        'nome' => 'Maria Santos',
        'email' => 'maria@email.com',
        'idade' => 25
    ]);

    // Inserir perfil relacionado
    $userId = $db->lastInsertId();
    $sqlProfile = "INSERT INTO perfis (usuario_id, bio) VALUES (:user_id, :bio)";
    $db->ExecuteNonQuery($sqlProfile, [
        'user_id' => $userId,
        'bio' => 'Desenvolvedor PHP'
    ]);

    $db->commit();
    echo "Transação concluída com sucesso!\n";

} catch (Exception $e) {
    $db->rollback();
    echo "Erro na transação: " . $e->getMessage() . "\n";
}

// ============================================
// 7. QUERIES COMPLEXAS
// ============================================

// JOIN
$sqlJoin = "
    SELECT u.nome, u.email, p.bio
    FROM usuarios u
    INNER JOIN perfis p ON u.id = p.usuario_id
    WHERE u.ativo = :ativo
";
$resultJoin = $db->GetMany($sqlJoin, ['ativo' => 1]);

// Stored Procedure
$sqlProc = "EXEC sp_BuscarUsuarios @idade_minima = :idade";
$resultProc = $db->GetMany($sqlProc, ['idade' => 18]);

// COUNT
$sqlCount = "SELECT COUNT(*) as total FROM usuarios WHERE ativo = :ativo";
$result = $db->GetOne($sqlCount, ['ativo' => 1]);
echo "Total de usuários ativos: " . $result['total'] . "\n";

// ============================================
// 8. TRATAMENTO DE ERROS
// ============================================

// Verificar se a conexão foi estabelecida
if ($db->getConnection() === null) {
    die("Erro: Não foi possível conectar ao banco de dados\n");
}

// Verificar resultado de queries
$resultado = $db->GetOne("SELECT * FROM tabela_inexistente WHERE id = :id", ['id' => 1]);
if ($resultado === false) {
    echo "Erro ao executar a query. Verifique os logs.\n";
}

// ============================================
// 9. FECHAR CONEXÃO (opcional - fecha automaticamente)
// ============================================

$db->close();

echo "\nExemplos executados com sucesso!\n";
