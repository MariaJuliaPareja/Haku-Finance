// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

/**
 * @title TrustChainScore
 * @dev Smart contract para almacenar scores crediticios on-chain
 * @notice Diseñado para Scroll Sepolia Testnet
 */
contract TrustChainScore {
    
    // ========== STRUCTS ==========
    
    struct UserScore {
        uint256 score;          // Score crediticio (0-1000)
        uint256 timestamp;      // Última actualización
        uint256 totalSales;     // Total de ventas registradas
        bool exists;            // Flag de existencia
    }
    
    // ========== STATE VARIABLES ==========
    
    mapping(address => UserScore) public scores;
    address public oracle;
    uint256 public totalUsers;
    
    // ========== EVENTS ==========
    
    event ScoreUpdated(
        address indexed user,
        uint256 score,
        uint256 totalSales,
        uint256 timestamp
    );
    
    event OracleChanged(
        address indexed oldOracle,
        address indexed newOracle
    );
    
    // ========== MODIFIERS ==========
    
    modifier onlyOracle() {
        require(msg.sender == oracle, "Only oracle can call this");
        _;
    }
    
    // ========== CONSTRUCTOR ==========
    
    constructor() {
        oracle = msg.sender;
        emit OracleChanged(address(0), oracle);
    }
    
    // ========== ORACLE FUNCTIONS ==========
    
    /**
     * @dev Actualiza el score de un usuario
     * @param user Dirección del usuario
     * @param score Score crediticio (debe ser <= 1000)
     * @param totalSales Total de ventas del usuario
     */
    function updateScore(
        address user,
        uint256 score,
        uint256 totalSales
    ) external onlyOracle {
        require(user != address(0), "Invalid user address");
        require(score <= 1000, "Score must be <= 1000");
        require(totalSales > 0, "Total sales must be > 0");
        
        // Si es nuevo usuario, incrementar contador
        if (!scores[user].exists) {
            totalUsers++;
        }
        
        // Actualizar score
        scores[user] = UserScore({
            score: score,
            timestamp: block.timestamp,
            totalSales: totalSales,
            exists: true
        });
        
        emit ScoreUpdated(user, score, totalSales, block.timestamp);
    }
    
    /**
     * @dev Cambia la dirección del oracle
     * @param newOracle Nueva dirección del oracle
     */
    function changeOracle(address newOracle) external onlyOracle {
        require(newOracle != address(0), "Invalid oracle address");
        
        address oldOracle = oracle;
        oracle = newOracle;
        
        emit OracleChanged(oldOracle, newOracle);
    }
    
    // ========== VIEW FUNCTIONS ==========
    
    /**
     * @dev Obtiene el score de un usuario
     * @param user Dirección del usuario
     * @return score Score crediticio
     * @return timestamp Timestamp de última actualización
     * @return totalSales Total de ventas
     */
    function getScore(address user) external view returns (
        uint256 score,
        uint256 timestamp,
        uint256 totalSales
    ) {
        require(scores[user].exists, "User not found");
        
        UserScore memory userScore = scores[user];
        return (userScore.score, userScore.timestamp, userScore.totalSales);
    }
    
    /**
     * @dev Verifica si un usuario tiene score registrado
     * @param user Dirección del usuario
     * @return exists True si el usuario existe
     */
    function hasScore(address user) external view returns (bool) {
        return scores[user].exists;
    }
    
    /**
     * @dev Verifica elegibilidad para préstamo
     * @param user Dirección del usuario
     * @return eligible True si califica
     * @return maxAmount Monto máximo en soles
     */
    function checkLoanEligibility(address user) external view returns (
        bool eligible,
        uint256 maxAmount
    ) {
        if (!scores[user].exists) {
            return (false, 0);
        }
        
        uint256 score = scores[user].score;
        
        // Lógica de elegibilidad
        if (score >= 800) {
            return (true, 2000);  // 2000 soles
        } else if (score >= 700) {
            return (true, 1000);  // 1000 soles
        } else if (score >= 600) {
            return (true, 500);   // 500 soles
        } else {
            return (false, 0);    // No califica
        }
    }
    
    /**
     * @dev Obtiene estadísticas globales
     * @return users Total de usuarios con score
     */
    function getStats() external view returns (uint256 users) {
        return totalUsers;
    }
}
