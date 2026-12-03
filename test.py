import os
import shutil

import cv2
import numpy as np
from insightface.app import FaceAnalysis


def load_images(folder_path):
    """Load all image file paths from a given folder."""
    images = []
    for filename in os.listdir(folder_path):
        if filename.lower().endswith((".png", ".jpg", ".jpeg", ".bmp")):
            img_path = os.path.join(folder_path, filename)
            images.append(img_path)
    return images


def cosine_similarity(a, b):
    """Compare two face embeddings; closer to 1.0 means more similar."""
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


def create_symlink(target, link_name):
    """Create a symbolic link pointing to the target file."""
    try:
        os.symlink(target, link_name)
    except FileExistsError:
        pass  # Already linked, skip silently
    except OSError as e:
        print(f"Could not create symlink for {link_name}: {e}")
        print(
            "On Windows, you may need to enable Developer Mode or run as Administrator."
        )


def process_images(folder_path, similarity_threshold=0.5, doubtful_threshold=0.40):

    app = FaceAnalysis(name="buffalo_l", root="D:/AI/Models/InsightFace")
    app.prepare(ctx_id=0, det_size=(640, 640))

    images = load_images(folder_path)

    known_people = []
    person_count = 0

    doubtful_folder = os.path.join(folder_path, "Doubtful")
    os.makedirs(doubtful_folder, exist_ok=True)

    for img_path in images:
        # Skip already processed folders
        if os.path.dirname(img_path) != folder_path:
            continue

        print(f"Processing {img_path}")

        img = cv2.imread(img_path)

        if img is None:
            print("  Could not read image")
            continue

        faces = app.get(img)

        if len(faces) == 0:
            print("  No faces detected")
            continue

        matched_folders = set()
        is_doubtful = False

        for face in faces:
            embedding = face.embedding

            best_match = None
            best_score = -1

            for person in known_people:
                score = cosine_similarity(embedding, person["embedding"])

                if score > best_score:
                    best_score = score
                    best_match = person

            if best_match is not None and best_score >= similarity_threshold:
                matched_folders.add(best_match["folder"])

            elif best_match is not None and best_score >= doubtful_threshold:
                print(f"  Doubtful match: {best_score:.3f}")
                is_doubtful = True

            else:
                # New identity
                person_count += 1

                new_folder = os.path.join(folder_path, f"person_{person_count}")

                os.makedirs(new_folder, exist_ok=True)

                known_people.append({"embedding": embedding, "folder": new_folder})

                matched_folders.add(new_folder)

        # If any face is uncertain, send the image to Doubtful
        if is_doubtful:
            destination = os.path.join(doubtful_folder, os.path.basename(img_path))

            shutil.copy2(img_path, destination)

            print("  Moved to Doubtful folder")
            continue

        # Add image to matched person folders
        for person_folder in matched_folders:
            link_path = os.path.join(person_folder, os.path.basename(img_path))

            create_symlink(os.path.abspath(img_path), link_path)

        # Group photos
        if len(faces) > 1:
            group_folder = os.path.join(folder_path, "Group_Photos")

            os.makedirs(group_folder, exist_ok=True)

            link_path = os.path.join(group_folder, os.path.basename(img_path))

            create_symlink(os.path.abspath(img_path), link_path)


if __name__ == "__main__":
    folder_path = (
        "D:\\AI\\AI_TESTING\\image_segregation"  # Replace with your image folder path
    )
    process_images(folder_path)
