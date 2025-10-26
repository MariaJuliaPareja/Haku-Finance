import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { Button } from "@/components/ui/button";
import { Card } from "@/components/ui/card";
import { Progress } from "@/components/ui/progress";
import { getScore } from "@/lib/api";

const Dashboard = () => {
  const navigate = useNavigate();
  const [score, setScore] = useState(0);
  const [loading, setLoading] = useState(true);
  // TODO: Obtener userId de autenticación
  const userId = "user123"; // Temporal

  useEffect(() => {
    loadScore();
  }, []);

  const loadScore = async () => {
    try {
      setLoading(true);
      const data = await getScore(userId);
      setScore(data.score);
    } catch (error) {
      console.error("Error loading score:", error);
      // Si no hay score, mantener en 0
      setScore(0);
    } finally {
      setLoading(false);
    }
  };

  const progress = Math.min((score / 1000) * 100, 100);

  if (loading) {
    return <div className="flex min-h-screen items-center justify-center">
      <p>Cargando...</p>
    </div>;
  }

  return (
    <div className="flex min-h-screen flex-col bg-background p-6">
      <div className="mb-8 flex w-full max-w-md flex-col">
        <h2 className="text-2xl font-medium text-foreground">
          Hola,<br />
          emprendedor
        </h2>
      </div>

      <div className="flex flex-1 flex-col items-center justify-center space-y-8">
        <div className="relative">
          <div className="flex h-48 w-48 items-center justify-center rounded-full border-8 border-haku-green bg-haku-card">
            <div className="text-center">
              <div className="text-6xl font-bold text-haku-green">{score}</div>
              <div className="text-sm text-muted-foreground">Tu Score</div>
            </div>
          </div>
          <div className="absolute -bottom-2 -right-2 h-16 w-16 rounded-full border-4 border-haku-green bg-background" />
        </div>

        <Card className="w-full max-w-md border-haku-border bg-haku-card p-6">
          <div className="mb-3">
            <h3 className="text-sm font-medium text-muted-foreground">
              Progreso para tu meta
            </h3>
          </div>
          <Progress value={progress} className="h-3" />
          <div className="mt-2 text-right text-xs text-muted-foreground">
            {Math.round(progress)}%
          </div>
        </Card>
      </div>

      <div className="w-full max-w-md pt-8">
        <Button
          variant="haku"
          size="lg"
          className="w-full"
          onClick={() => navigate("/register-sale")}
        >
          Registrar venta
        </Button>
      </div>
    </div>
  );
};

export default Dashboard;