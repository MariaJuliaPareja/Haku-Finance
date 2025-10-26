import { useNavigate } from "react-router-dom";
import { Button } from "@/components/ui/button";
import { CheckCircle2 } from "lucide-react";

const Result = () => {
  const navigate = useNavigate();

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
            <p className="text-6xl font-bold text-foreground">S/ 800</p>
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
