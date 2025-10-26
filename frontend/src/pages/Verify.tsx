import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { Button } from "@/components/ui/button";
import { Card } from "@/components/ui/card";
import { ChevronLeft, Upload, Camera } from "lucide-react";

const Verify = () => {
  const navigate = useNavigate();
  const [selectedFile, setSelectedFile] = useState<File | null>(null);

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      setSelectedFile(e.target.files[0]);
    }
  };

  const handleSubmit = () => {
    navigate("/result");
  };

  return (
    <div className="flex min-h-screen flex-col bg-background p-6">
      <div className="mb-8 flex items-center">
        <button
          onClick={() => navigate("/register-sale")}
          className="mr-4 text-foreground hover:text-haku-green transition-colors"
        >
          <ChevronLeft className="h-6 w-6" />
        </button>
        <h1 className="text-2xl font-semibold text-foreground">
          Verificar información
        </h1>
      </div>

      <div className="flex-1 space-y-6">
        <div className="space-y-4">
          <p className="text-foreground">
            ¡Buen trabajo! Para validar tus ventas, sube una foto de tu cuaderno
            de cuentas o de tu caja registradora de hoy.
          </p>

          <Card className="border-2 border-dashed border-haku-border bg-haku-card p-8">
            <label className="flex cursor-pointer flex-col items-center space-y-4">
              <input
                type="file"
                accept="image/*"
                capture="environment"
                onChange={handleFileChange}
                className="hidden"
              />
              
              {selectedFile ? (
                <div className="text-center">
                  <div className="mb-3 flex h-20 w-20 items-center justify-center rounded-full bg-haku-green/20">
                    <Camera className="h-10 w-10 text-haku-green" />
                  </div>
                  <p className="text-sm font-medium text-haku-green">
                    Foto seleccionada
                  </p>
                  <p className="mt-1 text-xs text-muted-foreground">
                    {selectedFile.name}
                  </p>
                </div>
              ) : (
                <div className="text-center">
                  <div className="mb-3 flex h-20 w-20 items-center justify-center rounded-full bg-haku-card">
                    <Upload className="h-10 w-10 text-muted-foreground" />
                  </div>
                  <p className="text-sm font-medium text-foreground">
                    Subir foto
                  </p>
                  <p className="mt-1 text-xs text-muted-foreground">
                    Toca para tomar o seleccionar foto
                  </p>
                </div>
              )}
            </label>
          </Card>

          <div className="rounded-lg border border-haku-border bg-haku-card/50 p-4">
            <p className="text-xs text-muted-foreground">
              💡 Tip: Asegúrate de que la foto sea clara y se puedan ver los
              registros de ventas del día.
            </p>
          </div>
        </div>
      </div>

      <div className="w-full pt-8">
        <Button
          variant="haku"
          size="lg"
          className="w-full"
          onClick={handleSubmit}
          disabled={!selectedFile}
        >
          Enviar y finalizar
        </Button>
      </div>
    </div>
  );
};

export default Verify;
