import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Card } from "@/components/ui/card";
import { ChevronLeft } from "lucide-react";

const RegisterSale = () => {
  const navigate = useNavigate();
  const [amount, setAmount] = useState("");
  const [paymentMethod, setPaymentMethod] = useState<"cash" | "yape">("cash");

  const handleSubmit = () => {
    if (amount) {
      navigate("/verify");
    }
  };

  return (
    <div className="flex min-h-screen flex-col bg-background p-6">
      <div className="mb-8 flex items-center">
        <button
          onClick={() => navigate("/dashboard")}
          className="mr-4 text-foreground hover:text-haku-green transition-colors"
        >
          <ChevronLeft className="h-6 w-6" />
        </button>
        <h1 className="text-2xl font-semibold text-foreground">
          Registrar venta
        </h1>
      </div>

      <div className="flex-1 space-y-6">
        <div className="space-y-2">
          <label className="text-sm text-muted-foreground">Monto</label>
          <div className="relative">
            <span className="absolute left-4 top-1/2 -translate-y-1/2 text-xl font-medium text-foreground">
              S/
            </span>
            <Input
              type="number"
              value={amount}
              onChange={(e) => setAmount(e.target.value)}
              placeholder="0"
              className="h-14 border-haku-border bg-haku-card pl-12 text-xl font-medium text-foreground placeholder:text-muted-foreground"
            />
          </div>
        </div>

        <div className="space-y-3">
          <label className="text-sm text-muted-foreground">
            Método de pago
          </label>
          <div className="grid grid-cols-2 gap-3">
            <Card
              className={`cursor-pointer border-2 p-4 transition-all ${
                paymentMethod === "cash"
                  ? "border-haku-green bg-haku-green/10"
                  : "border-haku-border bg-haku-card hover:border-haku-green/50"
              }`}
              onClick={() => setPaymentMethod("cash")}
            >
              <div className="text-center">
                <div className="mb-2 text-2xl">💵</div>
                <div className="font-medium text-foreground">Efectivo</div>
              </div>
            </Card>
            <Card
              className={`cursor-pointer border-2 p-4 transition-all ${
                paymentMethod === "yape"
                  ? "border-haku-green bg-haku-green/10"
                  : "border-haku-border bg-haku-card hover:border-haku-green/50"
              }`}
              onClick={() => setPaymentMethod("yape")}
            >
              <div className="text-center">
                <div className="mb-2 text-2xl">📱</div>
                <div className="font-medium text-foreground">Yape</div>
              </div>
            </Card>
          </div>
        </div>
      </div>

      <div className="w-full pt-8">
        <Button
          variant="haku"
          size="lg"
          className="w-full"
          onClick={handleSubmit}
          disabled={!amount}
        >
          Registrar
        </Button>
      </div>
    </div>
  );
};

export default RegisterSale;
