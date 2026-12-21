import sys
import torch
import torchvision

print("=== System & Environment ===")
print(f"Python Version:   {sys.version.split()[0]}")
print(f"PyTorch Version:  {torch.__version__}")
print(f"Torchvision:      {torchvision.__version__}")

print("\n=== GPU & CUDA Verification ===")
cuda_ok = torch.cuda.is_available()
print(f"CUDA Available:   {cuda_ok}")

if cuda_ok:
    print(f"PyTorch CUDA:     {torch.version.cuda}")
    print(f"cuDNN Version:    {torch.backends.cudnn.version()}")
    print(f"GPU Count:        {torch.cuda.device_count()}")
    print(f"Device Name:      {torch.cuda.get_device_name(0)}")
    
    # Run an actual matrix multiplication on the GPU to confirm it works
    try:
        x = torch.rand((1000, 1000), device="cuda")
        y = torch.matmul(x, x)
        print("GPU Compute Test: PASSED (Tensor allocated & computed on GPU)")
    except Exception as e:
        print(f"GPU Compute Test: FAILED ({e})")
else:
    print("WARNING: Running on CPU. PyTorch cannot detect your GPU.")

print("\n=== Project Dependencies Check ===")
packages = ["numpy", "pandas", "PIL", "sklearn", "matplotlib", "tqdm", "seaborn"]
for pkg in packages:
    try:
        mod = __import__(pkg)
        ver = getattr(mod, "__version__", "installed")
        print(f"[OK] {pkg}: {ver}")
    except ImportError:
        print(f"[MISSING] {pkg}")
