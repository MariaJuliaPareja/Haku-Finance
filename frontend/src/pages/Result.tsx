import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { Button } from "@/components/ui/button";
import { CheckCircle2 } from "lucide-react";
import { checkLoan } from "@/lib/api";

const Result = () => {
  const navigate = useNavigate();
  const [loanAmount, setLoanAmount] = useState(800);
  const [loading, setLoading] = useState(true);

  // TODO: Obtener wallet address de usuario
  const walletAddress = "0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb"; // Temporal

  useEffect(() => {
    loadLoanEligibility();
  }, []);

  const loadLoanEligibility = async () => {
    try {
      const data = await checkLoan(walletAddress);
      if (data.eligible) {
        setLoanAmount(data.max_amount);
      }
    } catch (error) {
      console.error("Error checking loan:", error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <div className="flex min-h-screen items-center justify-center">
      <p>Verificando elegibilidad...</p>
    </div>;
  }

  return (
    <div className="flex min-h-screen flex-col items-center justify-center bg-background p-6">
      <div className="w-full max-w-md space-y-8 text-center">
        <div className="flex justify-center">
          <div className="rounded-full bg-haku-green/20 p-6">
            <CheckCircle2 className="h-24 w-24 text-haku-green" strokeWidth={2} />
          </div>
        </div>

        <div className="space-y-4">
          <h1 className="text-5xl font-bold text-haku-green">¡Aprobado!</h1>
          
          <div className="space-y-2">
            <p className="text-lg text-foreground">Calificas para un préstamo de</p>
            <p className="text-6xl font-bold text-foreground">S/ {loanAmount}</p>
          </div>
        </div>

        <div className="rounded-lg border border-haku-green/30 bg-haku-green/10 p-4">
          <p className="text-sm text-foreground">
            🎉 ¡Felicidades! Has demostrado un excelente historial de ventas.
          </p>
        </div>

        <div className="pt-4">
          <Button
            variant="haku"
            size="lg"
            className="w-full"
            onClick={() => navigate("/dashboard")}
          >
            Entendido
          </Button>
        </div>
      </div>
    </div>
  );
};

export default Result;