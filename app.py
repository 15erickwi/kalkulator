"""Aplikasi kalkulator sederhana dengan halaman web dan REST API."""

from collections.abc import Mapping

from flask import Flask, jsonify, render_template, request


class Operation:
    """Kelas dasar operasi hitung."""

    def calculate(self, first, second):
        raise NotImplementedError("Subkelas harus mengisi metode calculate().")


class Calculator(Operation):
    """Kalkulator dengan state internal dan empat operasi dasar."""

    def __init__(self):
        self.__operations = {
            "tambah": lambda a, b: a + b,
            "kurang": lambda a, b: a - b,
            "kali": lambda a, b: a * b,
            "bagi": self._divide,
        }

    @staticmethod
    def _divide(first, second):
        if second == 0:
            raise ZeroDivisionError("Angka kedua tidak boleh 0 untuk pembagian.")
        return first / second

    def calculate(self, operation, first, second):
        """Validasi operasi lalu hitung dua angka."""
        # Perulangan mencari fungsi yang cocok dari dictionary operasi.
        for name, function in self.__operations.items():
            if name == operation:
                return function(first, second)
        raise ValueError("Operasi harus tambah, kurang, kali, atau bagi.")


app = Flask(__name__)
calculator = Calculator()


def parse_payload(payload):
    """Ambil dan validasi nilai dari data form atau JSON."""
    if not isinstance(payload, Mapping):
        raise ValueError("Kirim data sebagai formulir atau objek JSON.")

    operation = payload.get("operation")
    if not isinstance(operation, str) or not operation.strip():
        raise ValueError("Pilih salah satu operasi yang tersedia.")

    try:
        first = float(payload.get("first"))
        second = float(payload.get("second"))
    except (TypeError, ValueError):
        raise ValueError("Kedua input harus berupa angka.") from None

    return operation.strip().lower(), first, second


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/calculate")
def calculate_page():
    try:
        operation, first, second = parse_payload(request.form)
        result = calculator.calculate(operation, first, second)
        return render_template(
            "index.html", first=request.form.get("first", ""),
            second=request.form.get("second", ""), operation=operation,
            result=result,
        )
    except (ValueError, ZeroDivisionError) as error:
        return render_template(
            "index.html", first=request.form.get("first", ""),
            second=request.form.get("second", ""),
            operation=request.form.get("operation", ""), error=str(error),
        ), 400


@app.post("/api/calculate")
def calculate_api():
    """REST endpoint: menerima dan mengembalikan JSON."""
    payload = request.get_json(silent=True)
    try:
        operation, first, second = parse_payload(payload)
        result = calculator.calculate(operation, first, second)
        return jsonify({"ok": True, "operation": operation, "result": result}), 200
    except (ValueError, ZeroDivisionError) as error:
        return jsonify({"ok": False, "error": str(error)}), 400


if __name__ == "__main__":
    # 0.0.0.0 diperlukan agar server bisa diakses dari port container Docker.
    app.run(host="0.0.0.0", port=5000, debug=False)
