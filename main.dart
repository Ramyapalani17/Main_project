import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import 'providers/prediction_provider.dart';
import 'providers/auth_provider.dart';
import 'config/app_routes.dart';
import 'screens/auth/login_screen.dart';
import 'screens/auth/signup_screen.dart';
import 'screens/dashboard/dashboard_screen.dart';
import 'screens/prediction/prediction_input_screen.dart';
import 'screens/history/history_screen.dart';
import 'screens/splash/splash_screen.dart';

void main() {
  WidgetsFlutterBinding.ensureInitialized();

  // 🔥 Catch ALL errors (prevents silent black screen)
  FlutterError.onError = (FlutterErrorDetails details) {
    FlutterError.dumpErrorToConsole(details);
  };

  ErrorWidget.builder = (FlutterErrorDetails details) {
    return Material(
      child: Scaffold(
        appBar: AppBar(title: const Text('App Error')),
        body: Padding(
          padding: const EdgeInsets.all(16.0),
          child: SingleChildScrollView(
            child: Text(
              details.exceptionAsString(),
              style: const TextStyle(color: Colors.red),
            ),
          ),
        ),
      ),
    );
  };

  runApp(const AppWrapper());
}

class AppWrapper extends StatelessWidget {
  const AppWrapper({super.key});

  @override
  Widget build(BuildContext context) {
    return MultiProvider(
      providers: [
        ChangeNotifierProvider(create: (_) => AuthProvider()),
        ChangeNotifierProvider(create: (_) => PredictionProvider()),
      ],
      child: const DiabetesApp(),
    );
  }
}

class DiabetesApp extends StatelessWidget {
  const DiabetesApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'Diabetes Prediction System',

      theme: ThemeData(
        primarySwatch: Colors.blue,
        scaffoldBackgroundColor: Colors.white,
        fontFamily: 'Poppins',
      ),

      // 🔥 IMPORTANT: start directly on login to avoid splash startup issues
      home: const LoginScreen(),

      routes: {
        AppRoutes.splash: (context) => const SplashScreen(),
        AppRoutes.login: (context) => const LoginScreen(),
        AppRoutes.signup: (context) => const SignupScreen(),
        AppRoutes.predictionInput: (context) => const PredictionInputScreen(),
        AppRoutes.dashboard: (context) => const DashboardScreen(),
        AppRoutes.history: (context) => const HistoryScreen(),
        '/root': (context) =>
            const RootDecider(), // Special route for RootDecider
      },

      // 🔥 CRITICAL: prevents blank screen if route fails
      onUnknownRoute: (settings) {
        return MaterialPageRoute(
          builder: (_) => const LoginScreen(),
        );
      },
    );
  }
}

// RootDecider decides which screen to show based on authentication state
class RootDecider extends StatelessWidget {
  const RootDecider({super.key});

  @override
  Widget build(BuildContext context) {
    final auth = Provider.of<AuthProvider>(context);

    // Not logged in → Login screen
    if (!auth.isLoggedIn) {
      return const LoginScreen();
    }

    // New user (just signed up) → Go directly to prediction input
    if (auth.isNewUser) {
      return const PredictionInputScreen();
    }

    // Existing user → Show previous predictions in the dashboard
    return const DashboardScreen();
  }
}
