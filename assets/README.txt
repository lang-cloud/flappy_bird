Put any images, fonts, or sounds used by the game into this folder.

If you want the build script to automatically include a sample font, run:

    .\build.ps1 -IncludeAssets

This will create the folder (if missing) and download OpenSans-Regular.ttf into this folder.

When loading resources in code, use the resource_path(relative_path) helper so PyInstaller can find them at runtime:

    def resource_path(relative_path):
        try:
            base = sys._MEIPASS
        except Exception:
            base = os.path.abspath(os.path.dirname(__file__))
        return os.path.join(base, relative_path)

Example usage:

    font = pygame.font.Font(resource_path('assets/OpenSans-Regular.ttf'), 24)

