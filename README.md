# 🌭 Not Hot Dogs Detector

<div align="center">

![Main Interface](OutPut%20Images/Main.jpg)

### *"AI-powered hot dog detection that actually works!"* - Aditya Dhiman

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://python.org)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-red.svg)](https://pytorch.org)
[![Hugging Face](https://img.shields.io/badge/🤗-Hugging%20Face-yellow.svg)](https://huggingface.co)

</div>

## 🎯 What It Does

AI-powered hot dog detector using Google's Vision Transformer that achieves **99.8% accuracy**. Built by **Aditya Dhiman**.

- 🌭 **HOT DOG** - Detects hot dogs, corn dogs, frankfurters
- ❌ **NOT HOT DOG** - Everything else (burgers, pizza, etc.)

## 📸 Demo

### Menu Interface
![Menu Interface](OutPut%20Images/Menu.jpg)

### Live Camera Detection
![Hot Dog Detected](OutPut%20Images/LiveCamer1.png) ![Not Hot Dog](OutPut%20Images/LiveCamera2.png)

*Left: Hot dog detected ✅ | Right: Cheeseburger correctly rejected ❌*

## 🚀 Quick Start

1. **Install:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run:**
   ```bash
   python launcher.py
   ```

3. **Choose mode:**
   - **[1] 📱 Live Camera** - Real-time detection
   - **[2] 🎬 GitHub Demo** - Animated showcase  
   - **[3] 📊 Batch Process** - Analyze multiple images
   - **[4] 🥚 Easter Egg** - Aditya's special mode

## 📊 Example Output

```
🎯 RESULT: 🌭 HOT DOG!
📊 CONFIDENCE: 99.87%

📋 TOP PREDICTIONS:
  1. 🌭 hot dog, hotdog, red hot: 99.87%
  2. 🍽️ cheeseburger: 0.08%
  3. 🍽️ bagel, beigel: 0.03%
```

## 🛠️ Requirements

- Python 3.7+
- PyTorch
- Hugging Face Transformers
- OpenCV (for live camera)

---

<div align="center">

**Made with ❤️ and AI by Aditya Dhiman**

⭐ *Star this repo if you found it helpful!* ⭐

</div>