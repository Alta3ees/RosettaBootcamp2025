import torch
import esm
import time

# Load model
print("Loading ESMFold model...")
model = esm.pretrained.esmfold_v1()
model = model.eval()

# Move to GPU if available
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
model = model.to(device)
print(f"Using device: {device}")

# Your sequence (GFP - same as Activity 1)
sequence = "MSKGEELFTGVVPILVELDGDVNGHKFSVSGEGEGDATYGKLTLKFICTTGKLPVPWPTLVTTFSYGVQCFSRYPDHMKQHDFFKSAMPEGYVQERTIFFKDDGNYKTRAEVKFEGDTLVNRIELKGIDFKEDGNILGHKLEYNYNSHNVYIMADKQKNGIKVNFKIRHNIEDGSVQLADHYQQNTPIGDGPVLLPDNHYLSTQSALSKDPNEKRDHMVLLEFVTAAGITHGMDELYK"

# Run prediction with timing
print(f"Predicting structure for sequence of length {len(sequence)}...")
start_time = time.time()

with torch.no_grad():
    output = model.infer_pdb(sequence)

elapsed = time.time() - start_time
print(f"Prediction completed in {elapsed:.1f} seconds ({elapsed/60:.2f} minutes)")

# Save to file
output_file = "esmfold_gfp.pdb"
with open(output_file, "w") as f:
    f.write(output)

print(f"Structure saved to {output_file}")