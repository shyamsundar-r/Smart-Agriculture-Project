import 'package:flutter/material.dart';
import '../services/api_service.dart';
import '../widgets/input_field.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  final controllers = {
    "N": TextEditingController(),
    "P": TextEditingController(),
    "K": TextEditingController(),
    "temperature": TextEditingController(),
    "humidity": TextEditingController(),
    "ph": TextEditingController(),
    "rainfall": TextEditingController(),
  };

  String result = "";
  bool loading = false;

  Future<void> predict() async {
    setState(() => loading = true);

    try {
      final data = await ApiService.predictCrop({
        "N": double.parse(controllers["N"]!.text),
        "P": double.parse(controllers["P"]!.text),
        "K": double.parse(controllers["K"]!.text),
        "temperature": double.parse(controllers["temperature"]!.text),
        "humidity": double.parse(controllers["humidity"]!.text),
        "ph": double.parse(controllers["ph"]!.text),
        "rainfall": double.parse(controllers["rainfall"]!.text),
      });

      setState(() {
        result = "🌾 Best Crop: ${data['best_crop']}\n\n"
                 "💰 Top Crops: ${data['top_crops']}";
      });

    } catch (e) {
      setState(() => result = "❌ Error: $e");
    }

    setState(() => loading = false);
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text("🌱 Smart Agriculture AI")),
      body: Padding(
        padding: const EdgeInsets.all(16),
        child: ListView(
          children: [

            ...controllers.entries.map(
              (e) => InputField(label: e.key, controller: e.value),
            ),

            const SizedBox(height: 20),

            ElevatedButton(
              onPressed: loading ? null : predict,
              child: loading
                  ? const CircularProgressIndicator(color: Colors.white)
                  : const Text("Predict"),
            ),

            const SizedBox(height: 20),

            Text(result, style: const TextStyle(fontSize: 16)),
          ],
        ),
      ),
    );
  }
}