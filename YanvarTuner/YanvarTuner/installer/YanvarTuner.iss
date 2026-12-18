; Установщик «Январь Тюнер». Собирается через GitHub Actions (.github/workflows/build.yml)

#define MyAppName "Январь Тюнер"
#define MyAppVersion "0.1"
#define MyAppExe "YanvarTuner.exe"

[Setup]
AppId={{8F3C2A1E-5B7D-4E96-9C1A-2D4F6B8E0A13}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher=Yanvar Tuner
DefaultDirName={autopf}\YanvarTuner
DefaultGroupName={#MyAppName}
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
OutputDir=..\dist
OutputBaseFilename=YanvarTuner-Setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
UninstallDisplayName={#MyAppName}
UninstallDisplayIcon={app}\{#MyAppExe}

[Languages]
Name: "russian"; MessagesFile: "compiler:Languages\Russian.isl"

[Tasks]
Name: "desktopicon"; Description: "Создать значок на рабочем столе"; GroupDescription: "Дополнительно:"; Flags: unchecked

[Files]
Source: "..\dist\{#MyAppExe}"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\{#MyAppName}"; Filename: "{app}\{#MyAppExe}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExe}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExe}"; Description: "Запустить {#MyAppName}"; Flags: nowait postinstall skipifsilent

[Code]
function WebView2Installed(): Boolean;
const
  Key = 'SOFTWARE\Microsoft\EdgeUpdate\Clients\{F3017226-FE2A-4295-8BDF-00C3A9A7E4C5}';
var
  V: String;
begin
  Result := RegQueryStringValue(HKLM, Key, 'pv', V) or RegQueryStringValue(HKCU, Key, 'pv', V);
end;

function InitializeSetup(): Boolean;
begin
  Result := True;
  if not WebView2Installed() then
    MsgBox('Не найден компонент Microsoft Edge WebView2 Runtime. Без него окно программы не откроется. ' +
      'Установите его отсюда: https://developer.microsoft.com/microsoft-edge/webview2/ ' +
      'Установка продолжится, но запускать программу стоит после установки WebView2.', mbInformation, MB_OK);
end;
