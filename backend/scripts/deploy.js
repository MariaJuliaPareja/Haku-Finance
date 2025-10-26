const hre = require("hardhat");
async function main() {
  console.log("Deploying TrustChainScore to Scroll Sepolia...\n");
  // Obtener deployer
  const [deployer] = await hre.ethers.getSigners();
  console.log("Deploying with account:", deployer.address);
  // Verificar balance
  const balance = await hre.ethers.provider.getBalance(deployer.address);
  console.log("Account balance:", hre.ethers.formatEther(balance), "ETH\n");
  if (balance === 0n) {
    console.log("ERROR: No tienes ETH en tu wallet!");
    console.log("Consigue ETH testnet en: https://scroll.io/faucet");
    process.exit(1);
  }
  // Deploy contrato
  const TrustChainScore = await hre.ethers.getContractFactory("TrustChainScore");
  const contract = await TrustChainScore.deploy();
  await contract.waitForDeployment();
  const contractAddress = await contract.getAddress();
  console.log("TrustChainScore deployed to:", contractAddress);
  console.log("Oracle address:", deployer.address);
  console.log("\nIMPORTANTE: Copia esta dirección a tu .env:");
  console.log(`CONTRACT_ADDRESS=${contractAddress}`);
  console.log(`ORACLE_ADDRESS=${deployer.address}`);
  console.log("\nView on Explorer:");
  console.log(`https://sepolia.scrollscan.com/address/${contractAddress}`);
  // Esperar un poco para que se propague
  console.log("\nEsperando confirmaciones...");
  await contract.deploymentTransaction().wait(5);
  console.log("\n¡Deployment completo!");
}
main()
  .then(() => process.exit(0))
  .catch((error) => {
    console.error(error);
    process.exit(1);
  });
