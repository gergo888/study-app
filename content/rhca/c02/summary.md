---
material: rhca
chapter: c02
title: Basic Command-Line Tools
title_hu: Alapvető parancssori eszközök
source_pages: 22-48
exam_objectives: RHCSA (EX200) · Understand and use essential tools
---

# Basic Command-Line Tools

## Accessing the Command Line {#access}
hu: A parancssor elérése

- **Unix design principles** {#access-unix-principles}
  - hu-title: A Unix tervezési elvei
  - en: Unix-like systems follow a few principles: **each program does one thing well**; complex tasks are solved by **piping** small tools together; **everything is a file** (even hardware interfaces appear in the file system); tools **avoid interactive input** (options and arguments are given on the command line); **configuration is stored in flat text files**.
  - hu: A Unix-szerű rendszerek néhány elvet követnek: **minden program egy dolgot csinál, de azt jól**; az összetett feladatokat kis eszközök **összefűzésével (pipe)** oldjuk meg; **minden fájl** (még a hardveres interfészek is megjelennek a fájlrendszerben); az eszközök **kerülik az interaktív bevitelt** (a kapcsolókat és argumentumokat a parancssorban kapják); a **konfiguráció egyszerű szöveges fájlokban** van.
  - concepts: one thing well | egy dolgot jól ; piping | pipe | összefűzés ; everything is a file | minden fájl ; text files | szöveges fájl | flat text

- **Ways to reach a shell** {#access-ways}
  - hu-title: Hogyan jutunk parancssorhoz
  - en: The most common way is **SSH**: `ssh user@host` (username, `@`, host name or IP). On the **first connection** ssh shows the server's **key fingerprint** and asks for confirmation. Locally you can open the **Terminal** app in GNOME (RHEL 10 ships **Ptyxis** instead of GNOME Terminal) or log in on a **text virtual console** (Ctrl+Alt+F2…F6).
  - hu: A leggyakoribb mód az **SSH**: `ssh user@host` (felhasználónév, `@`, gépnév vagy IP-cím). **Első kapcsolódáskor** az ssh megmutatja a szerver **kulcsának ujjlenyomatát (fingerprint)**, és megerősítést kér. Helyben megnyithatod a GNOME **Terminal** alkalmazását (a RHEL 10-ben a GNOME Terminal helyett **Ptyxis**), vagy beléphetsz egy **szöveges virtuális konzolon** (Ctrl+Alt+F2…F6).
  - concepts: ssh user@host | ssh ; fingerprint | ujjlenyomat ; Ptyxis | Terminal ; virtual console | virtuális konzol | Ctrl+Alt+F2

- **Web console (Cockpit)** {#access-web-console}
  - hu-title: Webkonzol (Cockpit)
  - en: The RHEL **web console** is based on **Cockpit** and listens on **port 9090** (`https://<server>:9090/`). Log in as a **regular user**, then turn on **administrative access** (it starts in *limited access* mode). Extra features come as **add-ons** from the *Applications* tab or as `cockpit-*` packages installed with dnf.
  - hu: A RHEL **webkonzolja** a **Cockpit** projektre épül, és a **9090-es porton** érhető el (`https://<szerver>:9090/`). **Normál felhasználóként** lépj be, majd kapcsold be az **adminisztrátori hozzáférést** (*limited access*, azaz korlátozott módban indul). További funkciók **kiegészítőként (add-on)** telepíthetők az *Applications* fülön vagy `cockpit-*` csomagként a dnf-fel.
  - concepts: Cockpit | webkonzol | web console ; 9090 ; administrative access | adminisztrátori hozzáférés | limited access ; add-ons | kiegészítő

## Running Commands in Bash Shell {#bash}
hu: Parancsok futtatása a Bash shellben

- **Parts of the Bash prompt** {#bash-prompt}
  - hu-title: A Bash prompt részei
  - en: The **shell** is the program you use to talk to the OS; RHEL's default is **Bash** ("Bourne Again Shell", after the original Unix `sh`). In `user@localhost:/usr/share/doc$` you see the **username**, `@`, the **host name** (up to the first dot), `:`, the **current working directory (CWD)** and `$` for a regular user or **`#` for root**. RHEL 10's colored prompt comes from the **bash-color-prompt** package (`PROMPT_DIRTRIM` in `/etc/profile.d/bash-color-prompt.sh` shortens the path).
  - hu: A **shell** az a program, amelyen keresztül az operációs rendszerrel kommunikálsz; a RHEL alapértelmezett shellje a **Bash** („Bourne Again Shell”, az eredeti Unix `sh` után). A `user@localhost:/usr/share/doc$` promptban a **felhasználónév**, a `@`, a **gépnév** (az első pontig), a `:`, az **aktuális munkakönyvtár (CWD)**, végül normál felhasználónál `$`, **rootnál `#`** látható. A RHEL 10 színes promptját a **bash-color-prompt** csomag adja (a `/etc/profile.d/bash-color-prompt.sh` fájl `PROMPT_DIRTRIM` változója rövidíti az útvonalat).
  - concepts: Bash | Bourne Again Shell ; current working directory | CWD | munkakönyvtár ; # root | hashmark ; $ regular user | dollár

- **Becoming root with su** {#bash-su}
  - hu-title: Root jogok su-val
  - en: **root** (UID 0) has near complete control and can destroy the system, so **don't log in as root unless necessary**. `su -` switches to **root** when no username is given; the **`-`** starts a **login shell**, which reads the login configuration files (as after a local or SSH login). Without `-` you get a **non-login shell**. Leave it with `exit` or **Ctrl+d**.
  - hu: A **root** (UID 0) szinte teljes kontrollal bír, és tönkre is teheti a rendszert, ezért **csak akkor lépj be rootként, ha muszáj**. A `su -` felhasználónév nélkül **rootra** vált; a **`-`** **login shellt** indít, amely beolvassa a bejelentkezési konfigurációs fájlokat (mint helyi vagy SSH-belépéskor). `-` nélkül **nem login (non-login) shellt** kapsz. Kilépés: `exit` vagy **Ctrl+d**.
  - concepts: su - ; login shell | bejelentkezési shell ; non-login shell ; root | UID 0 ; exit | Ctrl+d

- **sudo, whoami and id** {#bash-sudo-id}
  - hu-title: sudo, whoami és id
  - en: **`sudo <command>`** runs a single command as the superuser (or another user) and asks for **your own** password. **`whoami`** prints the **effective username**. **`id`** shows the **UID**, primary **GID**, all **groups** and the **SELinux context** of the current user — `whoami` is a subset of it.
  - hu: A **`sudo <parancs>`** egyetlen parancsot futtat superuserként (vagy más felhasználóként), és a **saját** jelszavadat kéri. A **`whoami`** az **effektív felhasználónevet** írja ki. Az **`id`** megmutatja az aktuális felhasználó **UID**-ját, elsődleges **GID**-ját, összes **csoportját** és **SELinux-kontextusát** – a `whoami` ennek csak egy része.
  - concepts: sudo ; whoami | effective username | effektív felhasználó ; id | uid gid ; SELinux context | SELinux-kontextus

- **Bash history and editing shortcuts** {#bash-shortcuts-history}
  - hu-title: Bash: előzmény- és szerkesztési gyorsbillentyűk
  - en: **Ctrl+r** searches the command history backwards (press again for the next match). **Alt+.** inserts the **last argument of the previous command**. **`!!`** runs the most recent command again. **Tab** autocompletes commands and arguments. **Ctrl+l** clears the screen like `clear`.
  - hu: A **Ctrl+r** visszafelé keres a parancselőzményekben (újra lenyomva a következő találat). Az **Alt+.** beszúrja az **előző parancs utolsó argumentumát**. A **`!!`** újra lefuttatja a legutóbbi parancsot. A **Tab** kiegészíti a parancsokat és argumentumokat. A **Ctrl+l** letörli a képernyőt, mint a `clear`.
  - concepts: Ctrl+r | reverse search | visszakeresés ; Alt+. | last argument | utolsó argumentum ; !! ; Tab | autocompletion | kiegészítés

- **Bash job-control and output shortcuts** {#bash-shortcuts-signals}
  - hu-title: Bash: folyamatvezérlő és kimeneti gyorsbillentyűk
  - en: **Ctrl+c** kills the foreground process (**SIGINT**). **Ctrl+z** pauses it (**SIGTSTP**); resume it with **`fg`** (foreground) or **`bg`** (background). **Ctrl+d** sends **end-of-file (EOF)** and logs out of the shell like `exit`. **Ctrl+s** stops terminal output, **Ctrl+q** resumes it.
  - hu: A **Ctrl+c** leállítja az előtérben futó folyamatot (**SIGINT**). A **Ctrl+z** felfüggeszti (**SIGTSTP**); folytatni az **`fg`** (előtér) vagy a **`bg`** (háttér) paranccsal lehet. A **Ctrl+d** **fájlvége (EOF)** jelet küld, és az `exit`-hez hasonlóan kilép a shellből. A **Ctrl+s** megállítja a terminál kimenetét, a **Ctrl+q** folytatja.
  - concepts: Ctrl+c | SIGINT ; Ctrl+z | SIGTSTP ; fg | bg ; Ctrl+d | EOF | end-of-file | fájlvége ; Ctrl+s | Ctrl+q

- **Command syntax: options and arguments** {#bash-syntax}
  - hu-title: Parancsszintaxis: kapcsolók és argumentumok
  - en: A command is its **name**, then **options** (modify behavior) and **arguments** (what it works on, e.g. a file). One-letter **short options** use **one dash** and can be **joined** (`-a -b -c` = `-abc`); word **long options** use **two dashes** (`--help`). Exceptions exist: `find` uses one dash for long options, `tar` accepts options without a dash. **`;`** runs several commands one after another.
  - hu: A parancs a **nevéből**, majd **kapcsolókból (opciókból)** – ezek módosítják a működést – és **argumentumokból** áll (amin dolgozik, pl. egy fájl). Az egybetűs **rövid kapcsolók** **egy kötőjellel** kezdődnek, és **összevonhatók** (`-a -b -c` = `-abc`); a szóból álló **hosszú kapcsolók** **két kötőjellel** (`--help`). Vannak kivételek: a `find` egy kötőjelet használ hosszú kapcsolóknál, a `tar` kötőjel nélkül is elfogadja a kapcsolókat. A **`;`** több parancsot futtat egymás után.
  - concepts: options | kapcsoló | opció ; arguments | argumentum ; one dash | egy kötőjel | short option ; two dashes | két kötőjel | long option ; semicolon | pontosvessző

- **Three kinds of commands** {#bash-command-types}
  - hu-title: A parancsok három fajtája
  - en: Commands are **internal (built-in)** — part of the shell itself, like `cd`; **external** — executable files on disk, like `/usr/bin/ls`; or **aliases** — user-defined shortcuts for other commands.
  - hu: A parancsok lehetnek **belsők (built-in)** – magának a shellnek a részei, mint a `cd`; **külsők** – a lemezen lévő futtatható fájlok, mint a `/usr/bin/ls`; vagy **aliasok** – felhasználó által definiált rövidítések más parancsokra.
  - concepts: built-in | internal | belső ; external | külső | executable file | futtatható fájl ; alias

## How to Get Help for Command-Line Tools {#help}
hu: Súgó a parancssori eszközökhöz

- **Reading a command synopsis** {#help-syntax-conventions}
  - hu-title: A parancsszintaxis jelölései
  - en: `-h`/`--help` prints a short description and the **synopsis**. In it, **`[ ]`** marks something **optional** (brackets can be nested: `uniq [INPUT [OUTPUT]]` — OUTPUT only together with INPUT); **CAPS or `< >`** mark **variable data**; **`...`** means the item can be **repeated** (a list); **`A|B|C`** are **mutually exclusive** choices (e.g. the tar operation modes).
  - hu: A `-h`/`--help` rövid leírást és **szintaxist (synopsis)** ír ki. Ebben a **`[ ]`** **opcionális** elemet jelöl (egymásba ágyazható: `uniq [INPUT [OUTPUT]]` – OUTPUT csak INPUT-tal együtt adható meg); a **NAGYBETŰ vagy `< >`** **változó adatot** jelöl; a **`...`** azt jelenti, hogy az elem **ismételhető** (lista); az **`A|B|C`** **egymást kizáró** választás (pl. a tar működési módjai).
  - concepts: brackets optional | szögletes zárójel opcionális ; CAPS variable | nagybetű változó ; ... repeat | ismételhető | lista ; mutually exclusive | egymást kizáró

- **Standard man page headings** {#help-man-headings}
  - hu-title: A man oldalak szokásos fejezetei
  - en: A man page (`man man` explains man itself) is divided into standard headings: **NAME** (one-line description), **SYNOPSIS** (syntax), **DESCRIPTION**, **OPTIONS**, **EXAMPLES** (ready-made recipes — useful in the exam), **FILES** (related files, e.g. configuration) and **SEE ALSO** (related tools and docs).
  - hu: A man oldal (a `man man` magát a man-t írja le) szabványos fejezetekre oszlik: **NAME** (egysoros leírás), **SYNOPSIS** (szintaxis), **DESCRIPTION** (leírás), **OPTIONS** (kapcsolók), **EXAMPLES** (kész receptek – vizsgán hasznos), **FILES** (kapcsolódó fájlok, pl. konfiguráció) és **SEE ALSO** (kapcsolódó eszközök és dokumentáció).
  - concepts: NAME ; SYNOPSIS | szintaxis ; EXAMPLES | példák ; FILES ; SEE ALSO

- **Manual sections** {#help-man-sections}
  - hu-title: A kézikönyv szekciói
  - en: Man pages are grouped into **sections**: **1** user commands, **2** system calls, **3** library calls, **4** special files (`/dev`), **5** file formats and conventions (e.g. `/etc/passwd`), **6** games, **7** miscellaneous (e.g. `regex(7)`, `glob(7)`), **8** system administration commands, **9** kernel routines. `write(1)` is the command, `write(2)` the system call. `man` shows the **lowest section** by default; `man 2 write` picks section 2.
  - hu: A man oldalak **szekciókba** tartoznak: **1** felhasználói parancsok, **2** rendszerhívások, **3** könyvtári függvények, **4** speciális fájlok (`/dev`), **5** fájlformátumok és konvenciók (pl. `/etc/passwd`), **6** játékok, **7** egyéb (pl. `regex(7)`, `glob(7)`), **8** rendszeradminisztrációs parancsok, **9** kernelrutinok. A `write(1)` a parancs, a `write(2)` a rendszerhívás. A `man` alapból a **legkisebb számú szekciót** mutatja; a `man 2 write` a 2-es szekciót választja.
  - concepts: 1 user commands | felhasználói parancs ; 5 file formats | fájlformátum ; 8 administration | adminisztráció ; man 2 write | section number | szekciószám

- **Searching man pages with man -k** {#help-man-k}
  - hu-title: Keresés a man oldalak között: man -k
  - en: **`man -k <keyword>`** searches the **NAME sections** of all man pages (e.g. `man -k passwd`). It needs the index built by **`mandb`**; on a fresh system it may return nothing. The index is refreshed **daily by cron** (package **man-db-cron**), or run `mandb` as root.
  - hu: A **`man -k <kulcsszó>`** az összes man oldal **NAME részében** keres (pl. `man -k passwd`). Ehhez a **`mandb`** által épített index kell; frissen telepített rendszeren ezért lehet, hogy semmit sem talál. Az indexet **naponta a cron** frissíti (**man-db-cron** csomag), vagy futtasd rootként a `mandb`-t.
  - concepts: man -k | apropos ; NAME section | NAME rész ; mandb | index ; man-db-cron | cron

- **Navigating in less** {#help-less}
  - hu-title: Navigálás a less-ben
  - en: man uses **`less`** as its pager (`less` is a more capable replacement for `more`). Scroll with the arrow keys and **PgUp/PgDn**; **`/text`** searches forward, **`n`** jumps to the next match, **`N`** searches backward; **`h`** shows help and **`q`** quits.
  - hu: A man a **`less`**-t használja lapozóként (a `less` a `more` fejlettebb utódja). Görgetés a nyílbillentyűkkel és a **PgUp/PgDn**-nel; a **`/szöveg`** előre keres, az **`n`** a következő találatra ugrik, az **`N`** visszafelé keres; a **`h`** súgót mutat, a **`q`** kilép.
  - concepts: less | pager | lapozó ; /text search | keresés ; n next | következő ; N backward | visszafelé ; q quit | kilépés

- **info, /usr/share/doc and Red Hat docs** {#help-other-sources}
  - hu-title: info, /usr/share/doc és a Red Hat dokumentáció
  - en: **`info`** is the GNU project's **hypertext** help system, richer than man; not every command has an info page and the **info** package is **not installed by default**. Most packages add a directory **`/usr/share/doc/<package>`** with license, sample configs and other extra docs. The official **Red Hat documentation** (docs.redhat.com) is **available during the exam**.
  - hu: Az **`info`** a GNU projekt **hipertext** súgórendszere, gazdagabb a man-nél; nem minden parancsnak van info oldala, és az **info** csomag **alapból nincs telepítve**. A legtöbb csomag létrehoz egy **`/usr/share/doc/<csomag>`** könyvtárat licenccel, minta-konfigurációkkal és egyéb dokumentációval. A hivatalos **Red Hat dokumentáció** (docs.redhat.com) **a vizsgán is elérhető**.
  - concepts: info | GNU hypertext | hipertext ; not installed by default | nincs telepítve ; /usr/share/doc ; Red Hat documentation | docs.redhat.com | exam | vizsga

## File System Hierarchy {#fhs}
hu: A fájlrendszer-hierarchia

- **/usr and the merged /bin, /sbin, /lib** {#fhs-usr}
  - hu-title: A /usr és az összevont /bin, /sbin, /lib
  - en: **`/usr`** holds installed programs, libraries and documentation. In RHEL 10 **`/bin`**, **`/sbin`**, **`/lib`** and **`/lib64`** are **symbolic links** to `usr/bin`, `usr/sbin`, `usr/lib`, `usr/lib64`: `/bin` has regular users' commands, `/sbin` administrators' commands, `/lib*` shared libraries. `man hier` and `man file-hierarchy` describe the layout.
  - hu: A **`/usr`** a telepített programokat, könyvtárakat és dokumentációt tárolja. A RHEL 10-ben a **`/bin`**, **`/sbin`**, **`/lib`** és **`/lib64`** **szimbolikus linkek** a `usr/bin`, `usr/sbin`, `usr/lib`, `usr/lib64` könyvtárakra: a `/bin` a normál felhasználók parancsait, a `/sbin` az adminisztrátori parancsokat, a `/lib*` a megosztott könyvtárakat tartalmazza. A szerkezetet a `man hier` és a `man file-hierarchy` írja le.
  - concepts: /usr ; symbolic link | symlink | szimbolikus link ; /sbin administrator | adminisztrátor ; man hier | file-hierarchy

- **/etc, /home and /root** {#fhs-etc-home-root}
  - hu-title: /etc, /home és /root
  - en: **`/etc`** holds **system-specific configuration**. **`/home`** contains regular users' home directories (subdirectory named after the user), often on a separate or network file system. **`/root`** is the **root user's home**; it is kept outside `/home` so the administrator can still log in if `/home` fails to mount. Don't confuse the root user with the **root directory `/`**.
  - hu: Az **`/etc`** a **rendszerspecifikus konfigurációt** tárolja. A **`/home`** a normál felhasználók saját könyvtárait tartalmazza (az alkönyvtár neve általában a felhasználó neve), gyakran külön vagy hálózati fájlrendszeren. A **`/root`** a **root felhasználó saját könyvtára**; azért van a `/home`-on kívül, hogy az adminisztrátor akkor is be tudjon lépni, ha a `/home` nem csatolható. Ne keverd a root felhasználót a **gyökérkönyvtárral (`/`)**.
  - concepts: /etc configuration | konfiguráció ; /home ; /root | root home ; root directory | gyökérkönyvtár | /

- **/var, /tmp and /run** {#fhs-var-tmp-run}
  - hu-title: /var, /tmp és /run
  - en: **`/var`** holds dynamic data that must **survive a reboot**: logs (`/var/log`), web content (`/var/www`), VM images (`/var/lib/libvirt`) and long-lived temporary files (**`/var/tmp`**). **`/tmp`** is for temporary files and is **flushed at every reboot**. **`/run`** holds **runtime data that does not survive a reboot**, e.g. removable media mounted under `/run/media/<username>/`.
  - hu: A **`/var`** a **újraindítást túlélő** dinamikus adatokat tárolja: naplók (`/var/log`), webtartalom (`/var/www`), virtuális gépek képei (`/var/lib/libvirt`) és hosszabb életű ideiglenes fájlok (**`/var/tmp`**). A **`/tmp`** ideiglenes fájloknak való, és **minden újraindításkor kiürül**. A **`/run`** a **futásidejű adatokat** tárolja, amelyek **nem élik túl az újraindítást**, pl. a `/run/media/<felhasználó>/` alá csatolt cserélhető adathordozók.
  - concepts: /var survives reboot | túléli az újraindítást ; /var/log | naplók ; /tmp flushed | kiürül ; /run runtime | futásidejű

- **/dev, /proc, /sys and /boot** {#fhs-kernel-dirs}
  - hu-title: /dev, /proc, /sys és /boot
  - en: **`/dev`** is a pseudo file system of **device nodes**, managed by the kernel. **`/proc`** and **`/sys`** are **virtual file systems** that show kernel structures in memory (nothing is stored on disk) — a kind of kernel API. **`/boot`** holds the **Linux kernel and the bootloader**, usually on a separate partition (RHEL 10 cloud/KVM images have none).
  - hu: A **`/dev`** az **eszközfájlok (device node)** pszeudo-fájlrendszere, a kernel kezeli. A **`/proc`** és a **`/sys`** **virtuális fájlrendszerek**, amelyek a kernel memóriában lévő struktúráit mutatják (semmi sincs a lemezen) – egyfajta kernel API. A **`/boot`** a **Linux kernelt és a rendszerbetöltőt (bootloader)** tárolja, általában külön partíción (a RHEL 10 felhős/KVM lemezképeiben nincs külön `/boot`).
  - concepts: /dev device nodes | eszközfájl ; /proc | /sys | virtual file system | virtuális fájlrendszer ; /boot kernel | bootloader | rendszerbetöltő

- **/media, /mnt, /opt and /srv** {#fhs-media-opt}
  - hu-title: /media, /mnt, /opt és /srv
  - en: **`/media`** is meant for mounting **removable** devices and **`/mnt`** for **temporary** mounts. **`/opt`** is for optional **third-party packages** and **`/srv`** for **server data**; there is no standard layout for either and both are usually **empty** in RHEL.
  - hu: A **`/media`** a **cserélhető** eszközök, a **`/mnt`** az **ideiglenes** csatolások helye. Az **`/opt`** az opcionális **külső (third-party) csomagoké**, a **`/srv`** a **szerveradatoké**; egyiknek sincs szabványos szerkezete, és a RHEL-ben általában **üresek**.
  - concepts: /media removable | cserélhető ; /mnt temporary | ideiglenes ; /opt third-party | külső csomag ; /srv server data | szerveradat

- **Basic rules of the Linux file system** {#fhs-basics}
  - hu-title: A Linux-fájlrendszer alapszabályai
  - en: Names are **case-sensitive** (`File` and `file` differ). Directories are separated by **`/`** (not the Windows `\`). There is **one tree** starting at `/`: other file systems (USB drives, NFS) are **mounted** into an existing **empty directory**; files already in that directory are **hidden until unmount**. Names starting with a **dot** are **hidden** — not a security feature, they are just not shown by default (`ls -a`, Ctrl+h in Files).
  - hu: A nevekben **számít a kis- és nagybetű** (`File` és `file` különböző). A könyvtárakat **`/`** választja el (nem a Windows-os `\`). **Egyetlen fa** van, a `/`-től kezdve: a többi fájlrendszert (USB-meghajtó, NFS) egy meglévő **üres könyvtárba csatoljuk (mount)**; ha a könyvtárban már voltak fájlok, azok a **leválasztásig (unmount) nem látszanak**. A **ponttal kezdődő** nevek **rejtettek** – ez nem biztonsági funkció, csak alapból nem jelennek meg (`ls -a`, a Files-ban Ctrl+h).
  - concepts: case-sensitive | kis- és nagybetű ; one tree | egyetlen fa ; mount | csatolás ; hidden dot | rejtett | pont

- **Absolute and relative paths** {#fhs-paths}
  - hu-title: Abszolút és relatív útvonalak
  - en: An **absolute path** always starts at the root directory **`/`** (e.g. `/usr/share/doc`); a **relative path** starts at the **current working directory**. **`.`** is the current directory and **`..`** its **parent**; in `/` itself, `..` points to `/`. **`~`** is your home directory and **`~user`** another user's home.
  - hu: Az **abszolút útvonal** mindig a gyökérkönyvtárból (**`/`**) indul (pl. `/usr/share/doc`); a **relatív útvonal** az **aktuális munkakönyvtárból**. A **`.`** az aktuális könyvtár, a **`..`** a **szülőkönyvtár**; magában a `/`-ben a `..` önmagára mutat. A **`~`** a saját könyvtárad, a **`~user`** egy másik felhasználóé.
  - concepts: absolute path | abszolút útvonal ; relative path | relatív útvonal ; .. parent | szülőkönyvtár ; ~ home | saját könyvtár

## Managing Files and Directories {#files}
hu: Fájlok és könyvtárak kezelése

- **pwd and cd** {#files-pwd-cd}
  - hu-title: pwd és cd
  - en: After login the CWD is your **home directory**. **`pwd`** prints the CWD. **`cd`** (a shell **built-in**) changes it: `cd /usr/share/doc/bash` (absolute), `cd ../bash-completion` (relative), **`cd -`** goes back to the **previous directory**, and **`cd`** with no argument or **`cd ~`** goes **home**.
  - hu: Belépés után a munkakönyvtár a **saját (home) könyvtárad**. A **`pwd`** kiírja a munkakönyvtárat. A **`cd`** (a shell **beépített** parancsa) váltja: `cd /usr/share/doc/bash` (abszolút), `cd ../bash-completion` (relatív); a **`cd -`** visszalép az **előző könyvtárba**, az argumentum nélküli **`cd`** vagy a **`cd ~`** pedig **haza** visz.
  - concepts: pwd ; cd - previous | előző könyvtár ; cd ~ home | haza | saját könyvtár ; built-in | beépített

- **Useful ls options and tree** {#files-ls-options}
  - hu-title: Hasznos ls-kapcsolók és a tree
  - en: `ls` lists a directory (CWD by default). **`-a`** includes **hidden** files, **`-l`** gives the **long listing**, **`-h`** shows **human-readable** sizes (5K, 10M), **`-i`** prints **inode numbers**, and **`-d`** lists the **directory itself** instead of its content (`ls -ld Desktop/`). **`tree -L 2 /etc`** draws the directory tree down to **depth 2**.
  - hu: Az `ls` egy könyvtár tartalmát listázza (alapból a munkakönyvtárét). A **`-a`** a **rejtett** fájlokat is mutatja, a **`-l`** **hosszú listát** ad, a **`-h`** **ember számára olvasható** méreteket ír (5K, 10M), a **`-i`** az **inode-számokat**, a **`-d`** pedig magát a **könyvtárat** listázza a tartalma helyett (`ls -ld Desktop/`). A **`tree -L 2 /etc`** a könyvtárfát **2 szint mélységig** rajzolja ki.
  - concepts: -a hidden | rejtett ; -l long listing | hosszú lista ; -d directory itself | maga a könyvtár ; -h human-readable | olvasható méret ; tree -L | mélység

- **Columns of ls -l** {#files-ls-long}
  - hu-title: Az ls -l oszlopai
  - en: `ls -l` shows 7 columns: (1) **file type + 9 permission characters** + SELinux context indicator (`.`), (2) **number of hard links** (for an empty directory **2**, because of `.` and `..`), (3) **owner**, (4) **group**, (5) **size** in bytes, (6) **last modification time**, (7) **name**. Type characters: **`d`** directory, **`-`** regular file, **`l`** symbolic link, **`c`** character device (`/dev/urandom`), **`b`** block device (`/dev/vda`).
  - hu: Az `ls -l` 7 oszlopot mutat: (1) **fájltípus + 9 jogosultság-karakter** + SELinux-kontextus jelző (`.`), (2) **hard linkek száma** (üres könyvtárnál **2**, a `.` és a `..` miatt), (3) **tulajdonos**, (4) **csoport**, (5) **méret** bájtban, (6) **utolsó módosítás ideje**, (7) **név**. Típuskarakterek: **`d`** könyvtár, **`-`** normál fájl, **`l`** szimbolikus link, **`c`** karakteres eszköz (`/dev/urandom`), **`b`** blokkos eszköz (`/dev/vda`).
  - concepts: d directory | könyvtár ; l symbolic link | szimbolikus link ; c character device | karakteres eszköz ; b block device | blokkos eszköz ; hard links | link count | linkszám

- **Pathname globbing** {#files-globbing}
  - hu-title: Fájlnév-helyettesítés (globbing)
  - en: Bash expands wildcards in file names (see `glob(7)`): **`?`** matches **exactly one** character (never empty), **`*`** matches **any string, including the empty one**, **`[ABCD]`** matches **one character from the list** and **`[^ABCD]`** **one character not in the list**. Example: `rm file[^1]*` deletes every `file…` except those starting with `file1`.
  - hu: A Bash kifejti a fájlnevekben lévő helyettesítő karaktereket (lásd `glob(7)`): a **`?`** **pontosan egy** karakterre illeszkedik (üresre soha), a **`*`** **bármilyen szövegre, az üreset is beleértve**, az **`[ABCD]`** **egy, a listában szereplő karakterre**, a **`[^ABCD]`** pedig **egy, a listában nem szereplő karakterre**. Példa: a `rm file[^1]*` minden `file…` nevű fájlt töröl, kivéve a `file1`-gyel kezdődőket.
  - concepts: ? exactly one | pontosan egy karakter ; * any string | bármilyen szöveg ; [ABCD] one of | egy a listából ; [^ABCD] not | kivéve

- **Brace expansion, mkdir -p and touch** {#files-brace-mkdir-touch}
  - hu-title: Kapcsos zárójeles kifejtés, mkdir -p és touch
  - en: **Brace expansion** turns `file{A,B,C}.txt` into `fileA.txt fileB.txt fileC.txt`; **`{0..2}`** expands to a **sequence** (numbers or letters). **`mkdir -p backup/daily`** also creates **missing parent** directories. **`touch`** updates a file's **modification time**, or **creates an empty file** if it does not exist.
  - hu: A **kapcsos zárójeles kifejtés (brace expansion)** a `file{A,B,C}.txt`-ből `fileA.txt fileB.txt fileC.txt`-t csinál; a **`{0..2}`** **sorozatot** ad (számokból vagy betűkből). Az **`mkdir -p backup/daily`** a **hiányzó szülőkönyvtárakat** is létrehozza. A **`touch`** frissíti a fájl **módosítási idejét**, vagy **üres fájlt hoz létre**, ha még nem létezik.
  - concepts: brace expansion | kapcsos zárójel ; {0..2} sequence | sorozat ; mkdir -p parents | szülőkönyvtár ; touch empty file | üres fájl | timestamp | időbélyeg

- **cp and mv** {#files-cp-mv}
  - hu-title: cp és mv
  - en: **`cp`** copies (you end up with two copies), **`mv`** moves — the source disappears — and is also used to **rename**. An existing destination **file is overwritten**; with several sources the destination must be a **directory**. Directories need **`cp -r`** (recursive); `mv` moves a whole directory **without `-r`**. Both accept **`-i`** (ask before overwriting) and **`-f`** (don't ask).
  - hu: A **`cp`** másol (két példány lesz), az **`mv`** áthelyez – a forrás eltűnik –, és **átnevezésre** is ezt használjuk. A már létező célfájl **felülíródik**; több forrásnál a célnak **könyvtárnak** kell lennie. Könyvtárhoz **`cp -r`** (rekurzív) kell; az `mv` **`-r` nélkül** is áthelyez egy teljes könyvtárat. Mindkettő ismeri a **`-i`** (felülírás előtt kérdez) és a **`-f`** (nem kérdez) kapcsolót.
  - concepts: mv rename | átnevezés ; cp -r recursive | rekurzív ; overwritten | felülír ; -i interactive | kérdez ; -f force

- **rm and rmdir** {#files-rm-rmdir}
  - hu-title: rm és rmdir
  - en: **`rm`** deletes files; on a directory it fails unless you add **`-r`** (recursive, deletes the directory with all its content). **`rmdir`** deletes **only empty** directories. Like cp, rm has **`-i`** (confirm each file) and **`-f`** (never ask).
  - hu: Az **`rm`** fájlokat töröl; könyvtárra csak **`-r`** (rekurzív) kapcsolóval működik, ekkor a könyvtárat teljes tartalmával törli. Az **`rmdir`** **csak üres** könyvtárat töröl. A cp-hez hasonlóan az rm-nek is van **`-i`** (minden fájlnál megerősítést kér) és **`-f`** (soha nem kérdez) kapcsolója.
  - concepts: rm -r recursive | rekurzív ; rmdir empty | üres könyvtár ; -i confirm | megerősítés ; -f force

- **dd and du** {#files-dd-du}
  - hu-title: dd és du
  - en: **`dd`** ("data duplicator") copies **raw data** block by block: `dd if=/dev/urandom of=file1.txt bs=1M count=1` writes one 1 MiB block (**`if`** input file, **`of`** output file, **`bs`** block size, **`count`** number of blocks). **`/dev/urandom`** is the kernel's random-number character device. **`du -h`** estimates **disk space usage** of directories recursively in human-readable units.
  - hu: A **`dd`** („data duplicator”) **nyers adatot** másol blokkonként: a `dd if=/dev/urandom of=file1.txt bs=1M count=1` egy 1 MiB-os blokkot ír (**`if`** bemeneti fájl, **`of`** kimeneti fájl, **`bs`** blokkméret, **`count`** blokkok száma). A **`/dev/urandom`** a kernel véletlenszám-generátorának karakteres eszköze. A **`du -h`** a könyvtárak **lemezhasználatát** becsli rekurzívan, olvasható mértékegységekben.
  - concepts: dd raw data | nyers adat ; if= of= | input output ; bs block size | blokkméret ; du disk usage | lemezhasználat ; /dev/urandom | random | véletlen

- **Inodes** {#files-inode}
  - hu-title: Inode-ok
  - en: On **XFS** (RHEL's default file system) and **ext4** (the previous default) every file and directory has an **inode** (index descriptor) with a **unique number**. The inode stores the **metadata** — permissions, ownership, timestamps and **where the data is on disk** — but **not the file name** (names live in directories). `ls -i` shows inode numbers.
  - hu: Az **XFS**-en (a RHEL alapértelmezett fájlrendszere) és az **ext4**-en (az előző alapértelmezett) minden fájlnak és könyvtárnak van egy **inode**-ja (indexleíró) **egyedi számmal**. Az inode tárolja a **metaadatokat** – jogosultságok, tulajdonos, időbélyegek, és **hol vannak az adatok a lemezen** –, de **a fájlnevet nem** (a nevek a könyvtárakban vannak). Az `ls -i` megmutatja az inode-számokat.
  - concepts: inode | index descriptor | indexleíró ; metadata | metaadat ; XFS | ext4 ; ls -i

- **Hard links** {#files-hard-links}
  - hu-title: Hard linkek
  - en: **`ln file1.txt file3.txt`** creates a **hard link**: a second directory entry pointing to the **same inode**. The data is stored **once**, the **link count** rises to 2, and a change through either name shows in both. The data is freed only when the **link count reaches 0**. Hard links work **only within one file system** and **only for files**. Find all names of an inode with `find / -inum <n>` or `find / -samefile file1.txt`.
  - hu: Az **`ln file1.txt file3.txt`** **hard linket** hoz létre: egy második könyvtárbejegyzést, amely **ugyanarra az inode-ra** mutat. Az adat **egyszer** van tárolva, a **linkszám** 2-re nő, és bármelyik néven végzett módosítás mindkettőben látszik. Az adat csak akkor szabadul fel, amikor a **linkszám 0-ra csökken**. Hard link **csak egy fájlrendszeren belül** és **csak fájlokra** készíthető. Egy inode összes nevét a `find / -inum <n>` vagy a `find / -samefile file1.txt` adja meg.
  - concepts: same inode | ugyanaz az inode ; link count | linkszám ; one file system | egy fájlrendszer ; only files | csak fájl ; -samefile | -inum

- **Symbolic (soft) links** {#files-symlinks}
  - hu-title: Szimbolikus (soft) linkek
  - en: **`ln -s target linkname`** creates a **symbolic link**: a separate file of type **`l`** with **its own inode**, whose size equals the **length of the target path**. Symlinks can point to **directories** and **across file systems**. If the target is deleted the link remains but is **broken** ("No such file or directory"); `ls -l` highlights it in color.
  - hu: Az **`ln -s cél linknév`** **szimbolikus linket** hoz létre: egy **`l`** típusú külön fájlt **saját inode-dal**, amelynek a mérete a **célútvonal hossza**. Szimbolikus link mutathat **könyvtárra** és **másik fájlrendszerre** is. Ha a célt töröljük, a link megmarad, de **törött (broken)** lesz („No such file or directory”); az `ls -l` színnel kiemeli.
  - concepts: ln -s ; own inode | saját inode ; directories | könyvtár | across file systems | fájlrendszereken át ; broken link | törött link

## Standard File and Directory Permissions {#perms}
hu: Alapvető fájl- és könyvtárjogosultságok

- **Owner and group are stored as UID/GID** {#perms-ownership}
  - hu-title: A tulajdonos és a csoport UID/GID-ként tárolódik
  - en: Every file belongs to a **user and a group**; the file's metadata stores the numeric **UID** and **GID**. `ls` maps them to names using **`/etc/passwd`** and **`/etc/group`**. If you see a **number instead of a name**, the mapping is missing — e.g. the user was deleted, or the file system is remote and there is no matching local user.
  - hu: Minden fájl egy **felhasználóhoz és egy csoporthoz** tartozik; a metaadatok a numerikus **UID**-t és **GID**-t tárolják. Az `ls` az **`/etc/passwd`** és az **`/etc/group`** alapján fordítja ezeket nevekre. Ha **név helyett számot** látsz, hiányzik a megfeleltetés – pl. törölték a felhasználót, vagy távoli fájlrendszerről van szó, és nincs megfelelő helyi felhasználó.
  - concepts: UID | GID ; /etc/passwd ; /etc/group ; number instead of name | szám név helyett

- **Which permission set applies** {#perms-check-order}
  - hu-title: Melyik jogosultsághalmaz érvényes
  - en: Each process has a UID and one or more GIDs. Linux checks in order and applies **only the first match**: (1) if the process **UID matches the file owner**, the **user** permissions apply; (2) else if one of the process **GIDs matches the file's group**, the **group** permissions apply; (3) otherwise the **others** permissions apply. In `ls -l`, characters 2–4 are user, 5–7 group, 8–10 others.
  - hu: Minden folyamatnak van egy UID-ja és egy vagy több GID-ja. A Linux sorban ellenőriz, és **csak az első egyezést** alkalmazza: (1) ha a folyamat **UID-ja egyezik a fájl tulajdonosáéval**, a **felhasználói (user)** jogok érvényesek; (2) különben ha a folyamat valamelyik **GID-ja egyezik a fájl csoportjával**, a **csoport (group)** jogai; (3) egyébként a **többiek (others)** jogai. Az `ls -l`-ben a 2–4. karakter a user, az 5–7. a group, a 8–10. az others.
  - concepts: UID matches owner | tulajdonos ; group | csoport | GID ; others | többiek ; first match | első egyezés

- **r, w and x on files vs. directories** {#perms-rwx}
  - hu-title: r, w és x fájlon és könyvtáron
  - en: **`r`** — read the file / **list the files** in a directory. **`w`** — write the file / **change the directory's content** (create, delete, rename entries). **`x`** — execute the file / **access entries** in the directory (`cd` into it, long listing). A **`-`** in a position means that permission is absent.
  - hu: **`r`** – a fájl olvasása / a könyvtárban lévő **fájlok listázása**. **`w`** – a fájl írása / a **könyvtár tartalmának módosítása** (bejegyzések létrehozása, törlése, átnevezése). **`x`** – a fájl futtatása / a könyvtár **bejegyzéseinek elérése** (`cd` bele, hosszú listázás). Egy pozícióban álló **`-`** azt jelenti, hogy az a jog hiányzik.
  - concepts: r read list | olvasás listázás ; w write change content | írás módosítás ; x execute cd | futtatás belépés ; dash absent | hiányzik

- **chmod symbolic mode** {#perms-chmod-symbolic}
  - hu-title: chmod szimbolikus mód
  - en: Symbolic mode is **who + operator + permissions**. Who: **`u`** owner, **`g`** group, **`o`** others, **`a`** all (= ugo, **assumed if omitted**). Operator: **`+`** add, **`-`** remove, **`=`** set exactly. Permissions: `r`, `w`, `x` (also `s`, `t`, `X`). Several modes are joined with commas. From `rw-r--r--`: `chmod uo+x f` → `rwxr--r-x`; `chmod a=rw f` → `rw-rw-rw-`; `chmod ug+x,o-rw f` → `rwxr-x---`.
  - hu: A szimbolikus mód: **kire + művelet + jogok**. Kire: **`u`** tulajdonos, **`g`** csoport, **`o`** többiek, **`a`** mindenki (= ugo, **ez az alapértelmezés, ha elhagyod**). Művelet: **`+`** hozzáad, **`-`** elvesz, **`=`** pontosan beállít. Jogok: `r`, `w`, `x` (továbbá `s`, `t`, `X`). Több módot vesszővel fűzünk össze. `rw-r--r--`-ből: `chmod uo+x f` → `rwxr--r-x`; `chmod a=rw f` → `rw-rw-rw-`; `chmod ug+x,o-rw f` → `rwxr-x---`.
  - concepts: u g o a | user group others all ; + add | hozzáad ; - remove | elvesz ; = set exactly | beállít ; a assumed | alapértelmezett

- **chmod octal (numeric) mode** {#perms-chmod-octal}
  - hu-title: chmod oktális (numerikus) mód
  - en: In octal mode **r = 4, w = 2, x = 1**; add them up for **owner, group and others** and give one 3-digit number. `rw-` = 4+2 = **6**, `r-x` = 4+1 = **5**, `r--` = **4**, so `chmod 654 file` gives `rw-r-xr--`. Octal and symbolic mode **can't be combined** in one mode argument. **`chmod -R`** changes permissions recursively.
  - hu: Oktális módban **r = 4, w = 2, x = 1**; ezeket összeadjuk a **tulajdonosra, a csoportra és a többiekre**, és egy háromjegyű számot adunk meg. `rw-` = 4+2 = **6**, `r-x` = 4+1 = **5**, `r--` = **4**, így a `chmod 654 file` eredménye `rw-r-xr--`. Az oktális és a szimbolikus mód egy módargumentumon belül **nem kombinálható**. A **`chmod -R`** rekurzívan állít jogokat.
  - concepts: r=4 | 4 read ; w=2 | 2 write ; x=1 | 1 execute ; 654 ; chmod -R | recursive | rekurzív
  - figure: ![Octal (numeric) permissions: chmod 654 | Oktális (numerikus) jogosultságok: chmod 654](figures/p0041-x146.jpg)

- **Default permissions and umask** {#perms-umask}
  - hu-title: Alapértelmezett jogok és az umask
  - en: New **directories start from 777** and new **files from 666**; the **umask** is taken away from that base. The usual umask **0022** gives directories **755** (`rwxr-xr-x`) and files **644** (`rw-r--r--`). `umask` shows the value, `umask 027` sets it — only for the **current shell session**; the default is set in shell configuration files.
  - hu: Az új **könyvtárak 777-ből**, az új **fájlok 666-ból** indulnak; ebből vonódik le az **umask**. A szokásos **0022**-es umaskkal a könyvtárak **755** (`rwxr-xr-x`), a fájlok **644** (`rw-r--r--`) jogot kapnak. Az `umask` kiírja az értéket, az `umask 027` beállítja – de csak az **aktuális shell-munkamenetre**; az alapértéket a shell konfigurációs fájljai állítják be.
  - concepts: umask ; 0022 | 022 ; directory 777 | 755 ; file 666 | 644 ; current session | munkamenet

- **chown and chgrp** {#perms-chown-chgrp}
  - hu-title: chown és chgrp
  - en: **`chown user:group file`** changes owner and group and **requires root** (`sudo chown ftp:ftp file1`). With **`chgrp group file`** a file's owner can change its group, but only to a group **they are a member of**. Both take **`-R`** for recursive changes. On RHEL, **SELinux** adds mandatory access control on top of these standard permissions.
  - hu: A **`chown user:group file`** a tulajdonost és a csoportot módosítja, és **root jogot igényel** (`sudo chown ftp:ftp file1`). A **`chgrp csoport fájl`** paranccsal a fájl tulajdonosa megváltoztathatja a fájl csoportját, de csak olyan csoportra, **amelynek ő is tagja**. Mindkettő ismeri a rekurzív **`-R`** kapcsolót. RHEL-en ezek fölött a **SELinux** kötelező hozzáférés-szabályozása is érvényesül.
  - concepts: chown user:group ; root | sudo ; chgrp member | tag ; -R recursive | rekurzív ; SELinux

## Text Processing {#text}
hu: Szövegfeldolgozás

- **Standard input, output and error** {#text-std-streams}
  - hu-title: Szabványos bemenet, kimenet és hibakimenet
  - en: Every process has three standard channels with fixed **file descriptors**: **STDIN = 0** (keyboard by default), **STDOUT = 1** and **STDERR = 2** (both the terminal by default). A file descriptor is the number the OS gives to an open file — "everything is a file". **Nano**, installed by default, is the simple terminal editor (`^` = Ctrl in its help bar); Vim and Emacs are also available.
  - hu: Minden folyamatnak három szabványos csatornája van rögzített **fájlleíróval (file descriptor)**: **STDIN = 0** (alapból a billentyűzet), **STDOUT = 1** és **STDERR = 2** (alapból mindkettő a terminál). A fájlleíró az a szám, amelyet az OS egy megnyitott fájlnak ad – „minden fájl”. Az alapból telepített **Nano** az egyszerű terminálos szerkesztő (a súgósorában a `^` a Ctrl); Vim és Emacs is elérhető.
  - concepts: STDIN 0 ; STDOUT 1 ; STDERR 2 ; file descriptor | fájlleíró ; nano
  - figure: ![Standard input, output and error channels | Szabványos bemenet, kimenet és hibakimenet](figures/p0043-x156.jpg)

- **Redirecting output and errors** {#text-redirect-out}
  - hu-title: Kimenet és hibák átirányítása
  - en: **`>`** (= `1>`) sends **STDOUT** to a file and **overwrites** it; **`>>`** **appends**. **`2>`** sends **STDERR** to a file (overwrite), **`2>>`** appends. **`/dev/null`** is the "null device" — everything written to it is discarded: `find /etc -name passwd 2> /dev/null` shows only the results, without "Permission denied" errors.
  - hu: A **`>`** (= `1>`) a **STDOUT**-ot fájlba irányítja, és **felülírja** azt; a **`>>`** **hozzáfűz**. A **`2>`** a **STDERR**-t irányítja fájlba (felülírással), a **`2>>`** hozzáfűz. A **`/dev/null`** a „null eszköz” – minden, ami beleíródik, elvész: a `find /etc -name passwd 2> /dev/null` csak a találatokat mutatja, a „Permission denied” hibák nélkül.
  - concepts: > overwrite | felülír ; >> append | hozzáfűz ; 2> STDERR ; /dev/null | discard | eldob

- **Redirecting both streams and input** {#text-redirect-both-in}
  - hu-title: Mindkét kimenet és a bemenet átirányítása
  - en: **`&>`** redirects **STDOUT and STDERR together** to a file (overwrite) and **`&>>`** appends both. **`<`** makes a command read its **STDIN from a file** instead of the keyboard (e.g. `patch original.txt < patchfile`).
  - hu: Az **`&>`** a **STDOUT-ot és a STDERR-t együtt** irányítja fájlba (felülírással), az **`&>>`** mindkettőt hozzáfűzi. A **`<`** hatására a parancs a **STDIN-jét fájlból** olvassa a billentyűzet helyett (pl. `patch original.txt < patchfile`).
  - concepts: &> both | mindkettő ; &>> append | hozzáfűz ; < input from file | bemenet fájlból

- **Pipes and tee** {#text-pipes-tee}
  - hu-title: Pipe és tee
  - en: A **pipe** connects the **STDOUT of one command to the STDIN of the next**: `cat /etc/passwd | grep server`; several tools can be chained. STDERR is **not** passed through the pipe. **`tee file`** writes what it receives **to a file and to STDOUT at the same time**, so you can save intermediate results inside a pipeline.
  - hu: A **pipe (csővezeték)** az egyik parancs **STDOUT-ját a következő STDIN-jére** köti: `cat /etc/passwd | grep server`; több eszköz is összefűzhető. A STDERR **nem** megy át a pipe-on. A **`tee fájl`** a kapott adatot **egyszerre írja fájlba és a STDOUT-ra**, így egy csővezeték közbülső eredménye is elmenthető.
  - concepts: pipe | csővezeték ; STDOUT to STDIN | kimenet bemenetre ; tee | file and STDOUT | fájlba és kimenetre ; chain | összefűz
  - figure: ![Piping: cat /etc/passwd \| grep server | Pipe: cat /etc/passwd \| grep server](figures/p0045-x159.jpg)

- **head and tail** {#text-head-tail}
  - hu-title: head és tail
  - en: **`head`** prints the **first** part of a file, **`tail`** the **last** part — **10 lines by default**; **`-n N`** changes the number of lines (`head -n 3 /etc/passwd`, `tail -n 5 /etc/passwd`).
  - hu: A **`head`** a fájl **elejét**, a **`tail`** a **végét** írja ki – **alapból 10 sort**; a **`-n N`** kapcsolóval módosítható a sorok száma (`head -n 3 /etc/passwd`, `tail -n 5 /etc/passwd`).
  - concepts: head first | eleje ; tail last | vége ; 10 lines | 10 sor ; -n

- **cut and wc** {#text-cut-wc}
  - hu-title: cut és wc
  - en: **`cut`** extracts sections of each line: **`-d`** sets the **delimiter**, **`-f`** the **fields** — `cut -d: -f1,3 /etc/passwd` prints the user name and UID. **`wc`** counts **lines, words and bytes** of files or STDIN.
  - hu: A **`cut`** minden sorból részeket vág ki: a **`-d`** az **elválasztót**, az **`-f`** a **mezőket** adja meg – a `cut -d: -f1,3 /etc/passwd` a felhasználónevet és az UID-t írja ki. A **`wc`** a fájlok vagy a STDIN **sorait, szavait és bájtjait** számolja meg.
  - concepts: cut ; -d delimiter | elválasztó ; -f fields | mező ; wc lines words bytes | sor szó bájt

- **sort and uniq** {#text-sort-uniq}
  - hu-title: sort és uniq
  - en: **`sort`** orders lines **lexicographically in ascending order**. **`uniq`** reports or omits **repeated lines** — but only **adjacent** duplicates, so it is usually used **after sort**: `sort file | uniq`.
  - hu: A **`sort`** **lexikografikusan, növekvő sorrendbe** rendezi a sorokat. A **`uniq`** kiírja vagy kihagyja az **ismétlődő sorokat** – de csak az **egymás melletti** ismétlődéseket, ezért általában a **sort után** használjuk: `sort file | uniq`.
  - concepts: sort ascending | növekvő ; uniq repeated lines | ismétlődő sorok ; adjacent | egymás melletti ; after sort | sort után

- **diff and patch** {#text-diff-patch}
  - hu-title: diff és patch
  - en: **`diff`** compares files **line by line**; `diff -u original.txt modified.txt > patchfile` saves the differences in **unified format** as a patch file. **`patch`** applies it to the original: `patch original.txt < patchfile`.
  - hu: A **`diff`** **soronként** hasonlít össze fájlokat; a `diff -u original.txt modified.txt > patchfile` az eltéréseket **unified formátumban**, patchfájlként menti. A **`patch`** ezt alkalmazza az eredetire: `patch original.txt < patchfile`.
  - concepts: diff line by line | soronként ; -u unified ; patchfile | patch ; apply | alkalmaz

## Regular Expressions for Text Analysis {#regex}
hu: Reguláris kifejezések szövegelemzéshez

- **grep and its main options** {#regex-grep}
  - hu-title: A grep és fő kapcsolói
  - en: **`grep`** ("Global Regular Expression Print") prints the lines that match a **regular expression** — a search pattern made of **metacharacters**. Useful options: **`-i`** **ignore case**, **`-v`** show lines that **do not match**, **`-r`** search **recursively** in directories. Details: `regex(7)`.
  - hu: A **`grep`** („Global Regular Expression Print”) a **reguláris kifejezésre** illeszkedő sorokat írja ki – ez **metakarakterekből** álló keresési minta. Hasznos kapcsolók: **`-i`** **kis- és nagybetűt nem különböztet**, **`-v`** a **nem illeszkedő** sorokat mutatja, **`-r`** **rekurzívan** keres a könyvtárakban. Részletek: `regex(7)`.
  - concepts: grep | Global Regular Expression Print ; -i ignore case | kisbetű nagybetű ; -v invert | nem illeszkedő ; -r recursive | rekurzív

- **Anchors and bracket expressions** {#regex-anchors}
  - hu-title: Horgonyok és szögletes zárójeles kifejezések
  - en: **`^`** anchors the **start of the line**, **`$`** the **end**. **`[aA]`** or **`[a-c]`** matches **one character** from the set; a **`^` inside the brackets negates** it. **`.`** matches **any single character**. `grep ^[aA] file` → lines starting with a or A; `grep ^[^a-z]y file` → lines whose first character is not a lowercase letter and second is `y`.
  - hu: A **`^`** a **sor elejéhez**, a **`$`** a **sor végéhez** horgonyoz. Az **`[aA]`** vagy **`[a-c]`** **egyetlen karakterre** illeszkedik a halmazból; a **szögletes zárójelen belüli `^` tagadást** jelent. A **`.`** **bármely egy karakterre** illeszkedik. `grep ^[aA] file` → a vagy A betűvel kezdődő sorok; `grep ^[^a-z]y file` → olyan sorok, amelyek első karaktere nem kisbetű, a második pedig `y`.
  - concepts: ^ start of line | sor eleje ; $ end of line | sor vége ; [abc] one character | egy karakter ; [^...] negation | tagadás ; . any character | bármely karakter

- **Character classes** {#regex-classes}
  - hu-title: Karakterosztályok
  - en: Instead of listing characters you can use a **named character class** inside a bracket expression, written as **`[[:name:]]`** — e.g. **`[[:digit:]]`** for digits. `grep [[:digit:]]$ file` prints all lines that **end with a digit**.
  - hu: A karakterek felsorolása helyett **nevesített karakterosztályt** is használhatsz a szögletes zárójeles kifejezésben, **`[[:név:]]`** alakban – pl. **`[[:digit:]]`** a számjegyekre. A `grep [[:digit:]]$ file` minden olyan sort kiír, amely **számjegyre végződik**.
  - concepts: character class | karakterosztály ; [[:digit:]] | digit | számjegy ; ends with | végződik

- **Regex multipliers** {#regex-multipliers}
  - hu-title: Ismétlésjelzők (multiplikátorok)
  - en: Multipliers apply to the **preceding character**: **`*`** **zero or more** (`[12]*` matches empty, 1, 2, 12, 1212111…), **`+`** **one or more**, **`?`** **zero or one** (optional), **`\{n\}`** **exactly n**, **`\{n,\}`** **n or more**. In grep's basic syntax write `\+` and `\?`, or use **`grep -E`** (extended regex) for plain `+`, `?` and `{n}`.
  - hu: Az ismétlésjelzők az **előttük álló karakterre** vonatkoznak: **`*`** **nulla vagy több** (`[12]*` illeszkedik az üresre, 1-re, 2-re, 12-re, 1212111-re…), **`+`** **egy vagy több**, **`?`** **nulla vagy egy** (opcionális), **`\{n\}`** **pontosan n**, **`\{n,\}`** **legalább n**. A grep alapszintaxisában `\+` és `\?` kell, vagy használd a **`grep -E`**-t (kiterjesztett regex) a sima `+`, `?` és `{n}` jelekhez.
  - concepts: * zero or more | nulla vagy több ; + one or more | egy vagy több ; ? zero or one | nulla vagy egy ; {n} exactly n | pontosan n ; grep -E | extended | kiterjesztett

- **Alternation and word boundaries** {#regex-alternation}
  - hu-title: Alternatívák és szóhatárok
  - en: **`a|b`** (alternation) matches **either a or b** (`\|` in basic grep, plain `|` with `grep -E`). **`\b`** matches a **word boundary** — the position between a word character and a non-word character; **`\B`** matches a **non-boundary** position.
  - hu: Az **`a|b`** (alternatíva) **vagy a-ra, vagy b-re** illeszkedik (alap grepben `\|`, `grep -E`-vel sima `|`). A **`\b`** **szóhatárra** illeszkedik – a szókarakter és a nem szókarakter közötti pozícióra; a **`\B`** a **nem szóhatár** pozíciókra.
  - concepts: alternation | alternatíva | either or | vagy ; \b word boundary | szóhatár ; \B non-boundary | nem szóhatár

## Working with Archive Tools {#archive}
hu: Archiválóeszközök használata

- **Archiving vs. compression** {#archive-vs-compression}
  - hu-title: Archiválás és tömörítés
  - en: In Unix/Linux these are **different concepts**. **Archiving** consolidates files and directories **with their metadata into a single file** — **without** reducing size. **Compression** applies **size-reduction algorithms** (gzip, bzip2, xz). `tar` archives and can optionally compress.
  - hu: Unix/Linux alatt ez **két külön fogalom**. Az **archiválás** a fájlokat és könyvtárakat **metaadataikkal együtt egyetlen fájlba** gyűjti – méretcsökkentés **nélkül**. A **tömörítés** **méretcsökkentő algoritmusokat** alkalmaz (gzip, bzip2, xz). A `tar` archivál, és igény szerint tömörít is.
  - concepts: archiving | archiválás | single file | egy fájl ; compression | tömörítés ; metadata | metaadat ; no size reduction | méretcsökkentés nélkül

- **tar: create, list, extract** {#archive-tar-basics}
  - hu-title: tar: létrehozás, listázás, kibontás
  - en: **`tar -cvf test.tar test1/`** creates an archive: **`c`** create, **`v`** verbose, **`f`** archive **file name** (followed by it), then the files/directories to add. **`tar -tvf test.tar`** **lists** the contents without extracting, and **`tar -xvf test.tar`** **extracts** it.
  - hu: A **`tar -cvf test.tar test1/`** archívumot hoz létre: **`c`** létrehozás (create), **`v`** részletes kiírás (verbose), **`f`** az archívum **fájlneve** (utána következik), végül a hozzáadandó fájlok/könyvtárak. A **`tar -tvf test.tar`** kibontás nélkül **listázza** a tartalmat, a **`tar -xvf test.tar`** pedig **kibontja**.
  - concepts: c create | létrehoz ; t list | listáz ; x extract | kibont ; f file name | fájlnév ; v verbose

- **tar compression options** {#archive-tar-compression}
  - hu-title: A tar tömörítési kapcsolói
  - en: tar can compress the archive while creating it: **`-z`** **gzip** (`tar -czf test.tar.gz dir/`), **`-j`** **bzip2** (`.tar.bz2`), **`-J`** (capital) **xz** (`.tar.xz`). The algorithms differ in efficiency, so the resulting sizes differ.
  - hu: A tar létrehozáskor tömörítheti is az archívumot: **`-z`** **gzip** (`tar -czf test.tar.gz dir/`), **`-j`** **bzip2** (`.tar.bz2`), **`-J`** (nagy J) **xz** (`.tar.xz`). Az algoritmusok hatékonysága eltér, ezért a kapott méretek is különböznek.
  - concepts: -z gzip | .tar.gz ; -j bzip2 | .tar.bz2 ; -J xz | .tar.xz

- **Uncompressing with gunzip, bunzip2, unxz** {#archive-uncompress}
  - hu-title: Kicsomagolás: gunzip, bunzip2, unxz
  - en: **`gunzip test.tar.gz`**, **`bunzip2 test.tar.bz2`** and **`unxz test.tar.xz`** uncompress to `test.tar` and **delete the compressed file** afterwards. They **fail if `test.tar` already exists**. Then extract the archive with `tar xvf test.tar`.
  - hu: A **`gunzip test.tar.gz`**, a **`bunzip2 test.tar.bz2`** és az **`unxz test.tar.xz`** `test.tar`-rá csomagol ki, majd **törli a tömörített fájlt**. **Hibával leállnak, ha a `test.tar` már létezik**. Utána a `tar xvf test.tar` bontja ki az archívumot.
  - concepts: gunzip | gzip ; bunzip2 | bzip2 ; unxz | xz ; deletes compressed file | törli a tömörített fájlt ; fails if exists | már létezik

- **Bash for loop** {#archive-for-loop}
  - hu-title: Bash for ciklus
  - en: A **`for` loop** runs its body once for each value: `for i in {1..5}; do head -c 100 /dev/urandom > "test1/file$i"; done`. The body is between **`do`** and **`done`**; **`$i`** is the loop variable, here taking 1 to 5 via brace expansion.
  - hu: A **`for` ciklus** minden értékre egyszer lefuttatja a törzsét: `for i in {1..5}; do head -c 100 /dev/urandom > "test1/file$i"; done`. A törzs a **`do`** és a **`done`** között van; a **`$i`** a ciklusváltozó, amely itt kapcsos zárójeles kifejtéssel 1-től 5-ig vesz fel értékeket.
  - concepts: for loop | for ciklus ; do | done ; $i variable | változó ; {1..5}
