"""
align_compare.py — PyMOL structure alignment and RMSD comparison
Usage: run this script from PyMOL console:
    run /path/to/align_compare.py
Then call:
    align_compare("1gfl_native", "test_b5fdc_unrelaxed_rank_001_alphafold2_ptm_model_5_seed_000", "ptm0.439_r3_default")
"""

from pymol import cmd

def align_compare(ref, model1, model2,
                  ref_color="green",
                  model1_color="cyan",
                  model2_color="magenta"):
    """
    Aligns two models to a reference structure, colors them,
    renders as cartoon, and computes pairwise RMSDs.

    Parameters
    ----------
    ref     : str  — name of the reference object (already loaded in PyMOL)
    model1  : str  — name of first model
    model2  : str  — name of second model
    ref_color    : str — color for reference (default: green)
    model1_color : str — color for model1   (default: cyan)
    model2_color : str — color for model2   (default: magenta)
    """

    print("\n" + "="*60)
    print("STRUCTURE ALIGNMENT & RMSD COMPARISON")
    print("="*60)

    # --- Representation ---
    cmd.hide("everything")
    cmd.show("cartoon")

    # --- Color ---
    cmd.color(ref_color,    ref)
    cmd.color(model1_color, model1)
    cmd.color(model2_color, model2)
    print(f"\nColors assigned:")
    print(f"  {ref}    -> {ref_color}")
    print(f"  {model1} -> {model1_color}")
    print(f"  {model2} -> {model2_color}")

    # --- Align model1 -> ref ---
    print(f"\n[1] Aligning {model1} → {ref}")
    rmsd_1_ref = cmd.align(model1, ref)[0]
    print(f"    RMSD ({model1} vs {ref}): {rmsd_1_ref:.3f} Å")

    # --- Align model2 -> ref ---
    print(f"\n[2] Aligning {model2} → {ref}")
    rmsd_2_ref = cmd.align(model2, ref)[0]
    print(f"    RMSD ({model2} vs {ref}): {rmsd_2_ref:.3f} Å")

    # --- RMSD between model1 and model2 (after both are aligned to ref) ---
    print(f"\n[3] RMSD between {model1} and {model2} (post-alignment)")
    rmsd_1_2 = cmd.rms_cur(model1, model2)
    print(f"    RMSD ({model1} vs {model2}): {rmsd_1_2:.3f} Å")

    # --- Summary table ---
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    print(f"  {ref} vs {model1:<55} RMSD = {rmsd_1_ref:.3f} Å")
    print(f"  {ref} vs {model2:<55} RMSD = {rmsd_2_ref:.3f} Å")
    print(f"  {model1} vs {model2:<51} RMSD = {rmsd_1_2:.3f} Å")
    print("="*60 + "\n")

    # Orient the view nicely
    cmd.orient()
    cmd.zoom()

# Register as a PyMOL command so it's callable from the console
cmd.extend("align_compare", align_compare)

print("align_compare.py loaded.")
print('Usage: align_compare ref, model1, model2 [, ref_color [, model1_color [, model2_color]]]')
print('Example:')
print('  align_compare 1gfl_native, test_b5fdc_unrelaxed_rank_001_alphafold2_ptm_model_5_seed_000, ptm0.439_r3_default')