import { useNavigate } from "react-router-dom";
import { Button } from "@/components/ui/button";

const Home = () => {
  const navigate = useNavigate();

  return (
    <div className="flex min-h-screen flex-col items-center justify-between bg-background p-6 pb-12">
      <div className="flex w-full max-w-md flex-col items-start pt-12">
        <div className="mb-2 flex items-center gap-2">
          <div className="flex h-8 w-8 items-center justify-center rounded bg-haku-green">
            <span className="text-lg font-bold text-black">H</span>
          </div>
          <div className="flex flex-col">
            <span className="text-xs font-bold text-haku-green">HAKU</span>
            <span className="text-[10px] text-haku-green">FINANCE</span>
          </div>
        </div>
      </div>

      <div className="w-full max-w-md space-y-8">
        <h1 className="text-5xl font-bold leading-tight text-foreground">
          Vamos a<br />
          crecer<br />
          juntos
        </h1>
      </div>

      <div className="w-full max-w-md space-y-4">
        <Button
          variant="haku"
          size="lg"
          className="w-full"
          onClick={() => navigate("/dashboard")}
        >
          Comenzar
        </Button>
        
        <button
          className="w-full text-sm text-muted-foreground hover:text-foreground transition-colors"
          onClick={() => {}}
        >
          ¿Ya tienes una cuenta?{" "}
          <span className="text-foreground">Iniciar sesión</span>
        </button>
      </div>
    </div>
  );
};

export default Home;
