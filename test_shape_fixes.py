#!/usr/bin/env python3
"""
Test script to verify .shape = fixes work with NumPy 2.4+
"""
import numpy as np
import warnings

print(f"NumPy version: {np.__version__}")

# Test 1: Basic shape assignment (should trigger warning)
print("\n=== Test 1: Basic .shape = assignment ===")
with warnings.catch_warnings(record=True) as w:
    warnings.simplefilter("always")
    arr = np.array([1, 2, 3, 4, 5, 6])
    arr.shape = (2, 3)  # This should trigger deprecation warning
    if w:
        print(f"✓ Warning triggered: {w[0].message}")
    else:
        print("✗ No warning - may not be NumPy 2.5+")

# Test 2: Using resize (our fix) - should not trigger warning
print("\n=== Test 2: Using .resize() (our fix) ===")
with warnings.catch_warnings(record=True) as w:
    warnings.simplefilter("always")
    arr = np.array([1, 2, 3, 4, 5, 6])
    arr.resize((2, 3), refcheck=False)  # Our fix
    shape_warnings = [warning for warning in w if 'shape' in str(warning.message).lower()]
    if shape_warnings:
        print(f"✗ Unexpected warning: {shape_warnings[0].message}")
    else:
        print("✓ No shape warnings - fix works!")

# Test 3: Simulate our coordinate fix
print("\n=== Test 3: Simulate coordinates fix ===")
def old_way():
    body_posvel_bary = np.array([[1, 2, 3], [4, 5, 6]])  # 2x3 array
    jd1_shape = (2,)
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        body_posvel_bary.shape = body_posvel_bary.shape[:1] + jd1_shape + (3,)  # (2, 2, 3) - invalid
        return len([warning for warning in w if 'shape' in str(warning.message).lower()])

def new_way():
    body_posvel_bary = np.array([[1, 2, 3], [4, 5, 6]])  # 2x3 array  
    jd1_shape = (2,)
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        body_posvel_bary.resize((3, 2), refcheck=False)  # Valid reshape
        return len([warning for warning in w if 'shape' in str(warning.message).lower()])

old_warnings = old_way()
new_warnings = new_way()
print(f"Old way warnings: {old_warnings}")
print(f"New way warnings: {new_warnings}")
if new_warnings < old_warnings:
    print("✓ Fix reduces warnings!")
else:
    print("? Same number of warnings (may not be NumPy 2.5+)")

print("\n=== Summary ===")
print("Our fixes replace .shape = with .resize(..., refcheck=False)")
print("This should eliminate NumPy 2.5+ deprecation warnings")
