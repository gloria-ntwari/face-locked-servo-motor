
import numpy as np
import json
from pathlib import Path
import shutil

def rebrand_db():
    db_path = Path('data/db/face_db.npz')
    json_path = Path('data/db/face_db.json')
    history_dir = Path('data/face_histories')

    if not db_path.exists():
        print(f"Database not found at {db_path}")
        return

    # 1. Update NPZ
    print("Updating NPZ database...")
    data = np.load(str(db_path), allow_pickle=True)
    new_data = {}
    renamed = False
    
    for k in data.files:
        if k == 'Humura':
            print("Renaming 'Humura' -> 'Gloria'")
            new_data['Gloria'] = data[k]
            renamed = True
        else:
            new_data[k] = data[k]
            
    if renamed:
        np.savez_compressed(str(db_path), **new_data)
        print("NPZ updated successfully.")
    else:
        print("No 'Humura' found in NPZ.")

    # 2. Update JSON
    if json_path.exists():
        print("Updating JSON metadata...")
        with open(json_path, 'r') as f:
            meta = json.load(f)
        
        if 'Humura' in meta.get('names', []):
            meta['names'] = [n for n in meta['names'] if n != 'Humura']
            meta['names'].append('Gloria')
            meta['names'].sort()
            
            with open(json_path, 'w') as f:
                json.dump(meta, f, indent=2)
            print("JSON updated successfully.")
        else:
            print("No 'Humura' found in JSON names.")

    # 3. Clean History Logs
    print("Cleaning history logs...")
    deleted_count = 0
    for log_file in history_dir.glob('humura_history_*.txt'):
        try:
            log_file.unlink()
            deleted_count += 1
        except Exception as e:
            print(f"Error deleting {log_file}: {e}")
            
    print(f"Deleted {deleted_count} old history files.")
    
    # 4. Rename enrollment folder if exists
    enroll_path = Path('data/enroll/Humura')
    if enroll_path.exists():
        new_enroll_path = Path('data/enroll/Gloria')
        if not new_enroll_path.exists():
            print("Renaming enrollment folder...")
            shutil.move(str(enroll_path), str(new_enroll_path))
            print("Enrollment folder renamed.")
        else:
            print("Target enrollment folder already exists, skipping rename.")

if __name__ == "__main__":
    rebrand_db()
