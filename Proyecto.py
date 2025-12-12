int trigPin = 7;
int echoPin = 6;
int buzzerPin = 2;

void setup() {
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
  pinMode(buzzerPin, OUTPUT);

  Serial.begin(9600);   // Inicializa el serial monitor
}

void loop() {
  long dNota = distanciaNota();
  
  int frecuencia = 0;
  String nota = "";

  if      (dNota < 5)  { frecuencia = 261; nota = "DO"; }
  else if (dNota < 10) { frecuencia = 293; nota = "RE"; }
  else if (dNota < 15) { frecuencia = 329; nota = "MI"; }
  else if (dNota < 20) { frecuencia = 349; nota = "FA"; }
  else if (dNota < 25) { frecuencia = 392; nota = "SOL"; }
  else if (dNota < 30) { frecuencia = 440; nota = "LA"; }
  else if (dNota < 35) { frecuencia = 493; nota = "SI"; }
  else if (dNota < 40) { frecuencia = 523; nota = "DO agudo"; }
  else { frecuencia = 0; nota = "Silencio"; }

  if (frecuencia > 0) {
    tone(buzzerPin, frecuencia);
  } else {
    noTone(buzzerPin);
  }

  // Mostrar datos en el Serial Monitor
  Serial.print("Distancia: ");
  Serial.print(dNota);
  Serial.print(" cm   |   Frecuencia: ");
  Serial.print(frecuencia);
  Serial.print(" Hz   |   Nota: ");
  Serial.println(nota);

  delay(200);
}

long distanciaNota() {
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);

  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);

  digitalWrite(trigPin, LOW);

  long duracion = pulseIn(echoPin, HIGH, 30000); // timeout de 30 ms

  if (duracion == 0) return 999; // No detectó nada

  long distancia = duracion * 0.034 / 2;
  return distancia;
}
