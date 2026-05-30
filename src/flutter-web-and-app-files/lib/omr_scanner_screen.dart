// ============================================================
// FILE: omr_scanner_screen.dart
// SCANNER UI: Snapshot AR Integration (Server-Side Drawing)
// ============================================================

import 'dart:io';
import 'dart:convert';
import 'dart:typed_data';
import 'package:flutter/material.dart';
import 'package:camera/camera.dart';
import 'package:google_mlkit_barcode_scanning/google_mlkit_barcode_scanning.dart';
import 'package:http/http.dart' as http;
import 'omr_view_finder_mask.dart'; // Ensure yeh file same folder mein ho
import 'package:flutter/foundation.dart';
class OMRScannerScreen extends StatefulWidget {
  const OMRScannerScreen({super.key});

  @override
  State<OMRScannerScreen> createState() => _OMRScannerScreenState();
}

class _OMRScannerScreenState extends State<OMRScannerScreen> {
  // ── ☕ PREMIUM COFFEE THEME COLORS ──
  static const Color _bgOffWhite   = Color(0xFFFAF8F5);
  static const Color _primaryBrown = Color(0xFF8D6E63);
  static const Color _darkBrown    = Color(0xFF4E342E);

  // ── STATE VARIABLES ──
  int _currentScore = 0;
  int _totalQuestions = 0;
  List<int> _wrongQsList = [];
  String? _markedImageBase64; // 🚨 NAYA: Python se aane wali marked image!

  CameraController? _cameraController;
  bool _isCameraInitialized = false;
  bool _isProcessing = false;
  bool _scanComplete = false;
  
  String _expectedQrPayload = "";
  final BarcodeScanner _barcodeScanner = BarcodeScanner();
  bool _isScanningQR = false;

  @override
  void initState() {
    super.initState();
    _initializeCamera();
  }

  Future<void> _initializeCamera() async {
    try {
      final cameras = await availableCameras();
      final backCamera = cameras.firstWhere(
        (cam) => cam.lensDirection == CameraLensDirection.back,
        orElse: () => cameras.first,
      );

      _cameraController = CameraController(
        backCamera,
        ResolutionPreset.high,
        enableAudio: false,
        imageFormatGroup: Platform.isAndroid ? ImageFormatGroup.yuv420 : ImageFormatGroup.bgra8888,
      );

      await _cameraController!.initialize();
      await _cameraController!.setFlashMode(FlashMode.off);

      if (mounted) {
        setState(() {
          _isCameraInitialized = true;
        });
        _startQRScanner();
      }
    } catch (e) {
      debugPrint("Camera Error: $e");
    }
  }

  void _startQRScanner() {
    _cameraController?.startImageStream((CameraImage image) async {
      if (_isScanningQR || _expectedQrPayload.isNotEmpty || _isProcessing || _scanComplete) return;
      _isScanningQR = true;

      try {
        final WriteBuffer allBytes = WriteBuffer();
        for (final Plane plane in image.planes) {
          allBytes.putUint8List(plane.bytes);
        }
        final bytes = allBytes.done().buffer.asUint8List();

        final Size imageSize = Size(image.width.toDouble(), image.height.toDouble());
        final InputImageRotation imageRotation = InputImageRotationValue.fromRawValue(_cameraController!.description.sensorOrientation) ?? InputImageRotation.rotation0deg;
        final InputImageFormat inputImageFormat = InputImageFormatValue.fromRawValue(image.format.raw) ?? InputImageFormat.yuv420;

        final inputImageData = InputImageMetadata(
          size: imageSize,
          rotation: imageRotation,
          format: inputImageFormat,
          bytesPerRow: image.planes[0].bytesPerRow,
        );

        final inputImage = InputImage.fromBytes(bytes: bytes, metadata: inputImageData);
        final List<Barcode> barcodes = await _barcodeScanner.processImage(inputImage);

        for (Barcode barcode in barcodes) {
          if (barcode.rawValue != null && barcode.rawValue!.contains(':')) {
            setState(() {
              _expectedQrPayload = barcode.rawValue!;
            });
            break;
          }
        }
      } catch (e) {
        debugPrint("QR Scan Error: $e");
      } finally {
        _isScanningQR = false;
      }
    });
  }

  Future<void> _captureAndAnalyze() async {
    if (_cameraController == null || !_cameraController!.value.isInitialized) return;
    
    // Fallback QR Payload agar scan na ho paaye (Testing ke liye aasaan)
    if (_expectedQrPayload.isEmpty) {
      _expectedQrPayload = "10:ABCDABCDAB"; 
    }

    setState(() {
      _isProcessing = true;
    });

    try {
      // 1. Take Picture
      await _cameraController!.stopImageStream();
      final XFile imageFile = await _cameraController!.takePicture();

      // 2. Send to Python Server
      var request = http.MultipartRequest('POST', Uri.parse('https://afnanhassan2004-omr-backend-api.hf.space/process-omr/'));
      request.files.add(await http.MultipartFile.fromPath('file', imageFile.path));
      request.fields['qr_payload'] = _expectedQrPayload;

      var streamedResponse = await request.send();
      var response = await http.Response.fromStream(streamedResponse);
      
      // 3. Process Response
      if (response.statusCode == 200) {
        var resData = jsonDecode(response.body);

        if (resData['success'] == true) {
          setState(() {
            // 🚨 FIX: "as num?" lagane se Dart dono (15 aur 15.0) ko handle kar lega
            _currentScore = (resData['score'] as num?)?.toInt() ?? 0;
            
            // Server kabhi 'total' bhejta hai kabhi 'total_marks', isliye dono handle kiye hain
            _totalQuestions = (resData['total_marks'] as num?)?.toInt() ?? (resData['total'] as num?)?.toInt() ?? 0;
            _wrongQsList = List<int>.from(resData['wrong_qs'] ?? []);
            _markedImageBase64 = resData['marked_image']; // AR Image received!
            
            _isProcessing = false;
            _scanComplete = true;
          });
        } else {
          _showErrorDialog("Evaluation Failed", resData['error'] ?? "Unknown Error");
        }
      } else {
        _showErrorDialog("Server Error", "Backend is not reachable (Code: ${response.statusCode}).");
      }
    } catch (e) {
      _showErrorDialog("Network Exception", "Could not connect to Python Server. Is it running?\n$e");
    } finally {
      if (!_scanComplete && mounted) {
        setState(() => _isProcessing = false);
        _startQRScanner();
      }
    }
  }

  void _showErrorDialog(String title, String message) {
    setState(() => _isProcessing = false);
    showDialog(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text(title, style: const TextStyle(color: Colors.redAccent, fontWeight: FontWeight.bold)),
        content: Text(message),
        actions: [
          TextButton(
            onPressed: () {
              Navigator.of(ctx).pop();
              _startQRScanner();
            },
            child: const Text('RETRY'),
          )
        ],
      ),
    );
  }

  @override
  void dispose() {
    _cameraController?.dispose();
    _barcodeScanner.close();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final size = MediaQuery.of(context).size;

    return Scaffold(
      backgroundColor: Colors.black,
      body: Stack(
        children: [
          // 1. Camera Feed
          if (_isCameraInitialized)
            SizedBox(
              width: size.width,
              height: size.height,
              child: FittedBox(
                fit: BoxFit.cover,
                child: SizedBox(
                  width: _cameraController!.value.previewSize!.height,
                  height: _cameraController!.value.previewSize!.width,
                  child: CameraPreview(_cameraController!),
                ),
              ),
            ),

          // 2. View Finder Mask (Cutout)
          if (!_scanComplete)
            OMRViewfinderMask(screenSize: size),

          // 3. QR Status Indicator
          if (!_scanComplete)
            Positioned(
              top: 60, left: 0, right: 0,
              child: Center(
                child: Container(
                  padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
                  decoration: BoxDecoration(color: _expectedQrPayload.isNotEmpty ? Colors.green.withOpacity(0.8) : Colors.black54, borderRadius: BorderRadius.circular(20)),
                  child: Text(
                    _expectedQrPayload.isNotEmpty ? '✓ QR Payload Locked' : 'Searching for QR Code...',
                    style: const TextStyle(color: Colors.white, fontWeight: FontWeight.bold),
                  ),
                ),
              ),
            ),

          // 4. Capture Button
          if (!_scanComplete && !_isProcessing)
            Positioned(
              bottom: 45, left: 0, right: 0,
              child: Center(
                child: GestureDetector(
                  onTap: _captureAndAnalyze,
                  child: Container(
                    height: 80, width: 80,
                    decoration: BoxDecoration(shape: BoxShape.circle, border: Border.all(color: Colors.white, width: 4), color: _darkBrown.withOpacity(0.3)),
                    child: Center(child: Container(height: 60, width: 60, decoration: const BoxDecoration(shape: BoxShape.circle, color: Colors.white), child: const Icon(Icons.camera_enhance_rounded, color: _darkBrown, size: 28))),
                  ),
                ),
              ),
            ),

          // 5. Processing Overlay
          if (_isProcessing)
            Container(
              color: _darkBrown.withOpacity(0.88),
              child: Center(
                child: Column(
                  mainAxisSize: MainAxisSize.min,
                  children: const [
                    CircularProgressIndicator(color: _bgOffWhite),
                    SizedBox(height: 18),
                    Text('ANALYZING PIXELS & GRADING...', style: TextStyle(color: _bgOffWhite, letterSpacing: 2, fontWeight: FontWeight.bold)),
                  ],
                ),
              ),
            ),

          // 6. 🚨 THE "SNAPSHOT AR" RESULTS OVERLAY 🚨
          if (_scanComplete)
            _buildResultsOverlay(size),
        ],
      ),
    );
  }

  Widget _buildResultsOverlay(Size size) {
    return Container(
      width: double.infinity,
      height: double.infinity,
      color: _bgOffWhite,
      child: SafeArea(
        child: Column(
          children: [
            // Header
            Container(
              padding: const EdgeInsets.all(20),
              color: Colors.white,
              child: Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  const Text('EVALUATION RESULTS', style: TextStyle(color: _darkBrown, fontSize: 18, fontWeight: FontWeight.w900, letterSpacing: 1)),
                  IconButton(
                    icon: const Icon(Icons.close, color: _darkBrown),
                    onPressed: () {
                      setState(() {
                        _scanComplete = false;
                        _markedImageBase64 = null;
                        _startQRScanner();
                      });
                    },
                  )
                ],
              ),
            ),

            // AR Marked Image View
            Expanded(
              child: Padding(
                padding: const EdgeInsets.all(16.0),
                child: Container(
                  width: double.infinity,
                  decoration: BoxDecoration(
                    color: Colors.white,
                    borderRadius: BorderRadius.circular(16),
                    border: Border.all(color: _primaryBrown.withOpacity(0.3), width: 2),
                    boxShadow: [BoxShadow(color: Colors.black.withOpacity(0.05), blurRadius: 10)],
                  ),
                  child: ClipRRect(
                    borderRadius: BorderRadius.circular(14),
                    child: _markedImageBase64 != null
                        ? InteractiveViewer(
                            panEnabled: true,
                            minScale: 1.0,
                            maxScale: 4.0,
                            child: Image.memory(
                              base64Decode(_markedImageBase64!), // 👈 Decoding Base64 to Image!
                              fit: BoxFit.contain,
                            ),
                          )
                        : const Center(child: Text("AR Image not available.", style: TextStyle(color: Colors.grey))),
                  ),
                ),
              ),
            ),

            // Score Card
            Container(
              padding: const EdgeInsets.all(24),
              decoration: BoxDecoration(
                color: Colors.white,
                borderRadius: const BorderRadius.only(topLeft: Radius.circular(30), topRight: Radius.circular(30)),
                boxShadow: [BoxShadow(color: Colors.black.withOpacity(0.05), blurRadius: 10, offset: const Offset(0, -5))],
              ),
              child: Column(
                children: [
                  Row(
                    mainAxisAlignment: MainAxisAlignment.spaceAround,
                    children: [
                      Column(
                        children: [
                          const Text('FINAL SCORE', style: TextStyle(color: Colors.grey, fontSize: 12, fontWeight: FontWeight.bold)),
                          const SizedBox(height: 4),
                          Text('$_currentScore / $_totalQuestions', style: const TextStyle(color: _darkBrown, fontSize: 32, fontWeight: FontWeight.w900)),
                        ],
                      ),
                      Column(
                        children: [
                          const Text('ACCURACY', style: TextStyle(color: Colors.grey, fontSize: 12, fontWeight: FontWeight.bold)),
                          const SizedBox(height: 4),
                          Text('${((_currentScore / _totalQuestions) * 100).toStringAsFixed(1)}%', style: const TextStyle(color: Colors.green, fontSize: 32, fontWeight: FontWeight.w900)),
                        ],
                      ),
                    ],
                  ),
                  if (_wrongQsList.isNotEmpty) ...[
                    const SizedBox(height: 16),
                    Container(
                      padding: const EdgeInsets.all(12),
                      decoration: BoxDecoration(color: Colors.redAccent.withOpacity(0.1), borderRadius: BorderRadius.circular(8)),
                      child: Text('Wrong Questions: ${_wrongQsList.join(", ")}', style: const TextStyle(color: Colors.redAccent, fontWeight: FontWeight.bold)),
                    )
                  ],
                  const SizedBox(height: 24),
                  SizedBox(
                    width: double.infinity,
                    height: 54,
                    child: ElevatedButton.icon(
                      icon: const Icon(Icons.document_scanner, color: Colors.white),
                      label: const Text('SCAN ANOTHER PAPER', style: TextStyle(fontWeight: FontWeight.bold, fontSize: 14)),
                      style: ElevatedButton.styleFrom(backgroundColor: _primaryBrown, foregroundColor: Colors.white, shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12))),
                      onPressed: () {
                        setState(() {
                          _scanComplete = false;
                          _markedImageBase64 = null;
                          _startQRScanner();
                        });
                      },
                    ),
                  )
                ],
              ),
            )
          ],
        ),
      ),
    );
  }
}