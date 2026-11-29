---
material: rhca
chapter: c02
---

## access-unix-principles
- front-en: Name the five Unix design principles from this chapter.
- front-hu: Sorold fel a fejezetben szereplő öt Unix tervezési elvet!
- back-en: One program does one thing well · pipe small tools together · everything is a file · avoid interactive input · configuration in flat text files
- back-hu: Egy program egy dolgot csinál jól · kis eszközök összefűzése pipe-pal · minden fájl · nincs interaktív bevitel · konfiguráció egyszerű szöveges fájlokban

## access-ways
- front-en: What does ssh show and ask the first time you connect to a server?
- front-hu: Mit mutat és mit kérdez az ssh, amikor először kapcsolódsz egy szerverhez?
- back-en: The server's SSH key fingerprint, and it asks you to confirm before continuing.
- back-hu: A szerver SSH-kulcsának ujjlenyomatát (fingerprint), és megerősítést kér a folytatás előtt.

## access-ways (2)
- front-en: Which terminal application replaced GNOME Terminal in RHEL 10?
- front-hu: Melyik terminálalkalmazás váltotta fel a GNOME Terminalt a RHEL 10-ben?
- back-en: Ptyxis, a container-oriented terminal for GNOME.
- back-hu: A Ptyxis, egy konténerközpontú GNOME-terminál.

## access-web-console
- front-en: On which port does the RHEL web console (Cockpit) listen, and how should you log in?
- front-hu: Melyik porton érhető el a RHEL webkonzolja (Cockpit), és hogyan érdemes belépni?
- back-en: Port 9090 (https://server:9090/). Log in as a regular user, then turn on administrative access.
- back-hu: A 9090-es porton (https://szerver:9090/). Normál felhasználóként lépj be, majd kapcsold be az adminisztrátori hozzáférést.

## bash-prompt
- front-en: In the prompt user@localhost:/usr/share/doc$, what do "localhost", "/usr/share/doc" and "$" mean?
- front-hu: A user@localhost:/usr/share/doc$ promptban mit jelent a „localhost”, a „/usr/share/doc” és a „$”?
- back-en: Host name (up to the first dot) · current working directory · regular user ("#" would mean root).
- back-hu: Gépnév (az első pontig) · aktuális munkakönyvtár · normál felhasználó (a „#” rootot jelentene).

## bash-prompt (2)
- front-en: Which package provides RHEL 10's colored Bash prompt, and which variable trims the path in it?
- front-hu: Melyik csomag adja a RHEL 10 színes Bash promptját, és melyik változó rövidíti benne az útvonalat?
- back-en: bash-color-prompt; PROMPT_DIRTRIM in /etc/profile.d/bash-color-prompt.sh.
- back-hu: A bash-color-prompt; a /etc/profile.d/bash-color-prompt.sh fájl PROMPT_DIRTRIM változója.

## bash-su
- front-en: What is the difference between su - and su (without the dash)?
- front-hu: Mi a különbség a su - és a kötőjel nélküli su között?
- back-en: su - starts a login shell (reads the login configuration files); su starts a non-login shell. Both become root if no username is given.
- back-hu: A su - login shellt indít (beolvassa a bejelentkezési konfigurációs fájlokat); a su nem login shellt. Felhasználónév nélkül mindkettő rootra vált.

## bash-sudo-id
- front-en: What does the id command show?
- front-hu: Mit mutat az id parancs?
- back-en: The UID, primary GID, all groups and the SELinux context of the current user.
- back-hu: Az aktuális felhasználó UID-ját, elsődleges GID-ját, összes csoportját és SELinux-kontextusát.

## bash-sudo-id (2)
- front-en: What does sudo whoami print, and why?
- front-hu: Mit ír ki a sudo whoami, és miért?
- back-en: root — sudo runs the command as the superuser, and whoami prints the effective username.
- back-hu: root-ot – a sudo superuserként futtatja a parancsot, a whoami pedig az effektív felhasználónevet írja ki.

## bash-shortcuts-history
- front-en: Which Bash shortcut inserts the last argument of the previous command?
- front-hu: Melyik Bash-gyorsbillentyű szúrja be az előző parancs utolsó argumentumát?
- back-en: Alt+. (Alt and dot)
- back-hu: Alt+. (Alt és pont)

## bash-shortcuts-history (2)
- front-en: How do you search backwards through the Bash command history, and how do you re-run the last command?
- front-hu: Hogyan keresel visszafelé a Bash parancselőzményeiben, és hogyan futtatod újra a legutóbbi parancsot?
- back-en: Ctrl+r (press again for the next match); !! re-runs the most recent command.
- back-hu: Ctrl+r (újra lenyomva a következő találat); a !! újrafuttatja a legutóbbi parancsot.

## bash-shortcuts-signals
- front-en: What do Ctrl+c and Ctrl+z do to a foreground process (and which signals do they send)?
- front-hu: Mit csinál a Ctrl+c és a Ctrl+z az előtérben futó folyamattal (és milyen jelet küldenek)?
- back-en: Ctrl+c kills it (SIGINT); Ctrl+z pauses it (SIGTSTP) — resume with fg or bg.
- back-hu: A Ctrl+c leállítja (SIGINT); a Ctrl+z felfüggeszti (SIGTSTP) – az fg vagy bg folytatja.

## bash-shortcuts-signals (2)
- front-en: What does Ctrl+d do in a shell, and what do Ctrl+s / Ctrl+q do?
- front-hu: Mit csinál a Ctrl+d a shellben, és mit a Ctrl+s / Ctrl+q?
- back-en: Ctrl+d sends end-of-file (EOF) and logs out like exit. Ctrl+s stops terminal output, Ctrl+q resumes it.
- back-hu: A Ctrl+d fájlvége (EOF) jelet küld, és az exit-hez hasonlóan kilép. A Ctrl+s megállítja a terminál kimenetét, a Ctrl+q folytatja.

## bash-syntax
- front-en: How are short and long options written, and can short options be combined?
- front-hu: Hogyan írjuk a rövid és a hosszú kapcsolókat, és összevonhatók-e a rövidek?
- back-en: Short: one dash and one letter (-a); they can be joined (-abc). Long: two dashes and a word (--help).
- back-hu: Rövid: egy kötőjel és egy betű (-a); összevonhatók (-abc). Hosszú: két kötőjel és egy szó (--help).

## bash-syntax (2)
- front-en: Which two common tools break the usual dash conventions, and how?
- front-hu: Melyik két gyakori eszköz tér el a szokásos kötőjeles konvencióktól, és hogyan?
- back-en: find uses a single dash with long options (-name); tar accepts short options without any dash (tar xvf).
- back-hu: A find egy kötőjelet használ hosszú kapcsolóknál (-name); a tar kötőjel nélkül is elfogadja a rövid kapcsolókat (tar xvf).

## bash-command-types
- front-en: What are the three kinds of commands in Bash?
- front-hu: Milyen három fajtája van a parancsoknak a Bashben?
- back-en: Internal (built-in, part of the shell, e.g. cd), external (executable files, e.g. /usr/bin/ls) and aliases (user-defined shortcuts).
- back-hu: Belső (built-in, a shell része, pl. cd), külső (futtatható fájlok, pl. /usr/bin/ls) és aliasok (felhasználói rövidítések).

## help-syntax-conventions
- front-en: In a command synopsis, what do [ ], CAPS/< >, ... and A|B|C mean?
- front-hu: Egy parancs szintaxisleírásában mit jelent a [ ], a NAGYBETŰ/< >, a ... és az A|B|C?
- back-en: [ ] optional · CAPS or < > variable data · ... can be repeated (a list) · A|B|C mutually exclusive choices
- back-hu: [ ] opcionális · NAGYBETŰ vagy < > változó adat · ... ismételhető (lista) · A|B|C egymást kizáró választás

## help-syntax-conventions (2)
- front-en: In uniq [OPTION]... [INPUT [OUTPUT]], can you give OUTPUT without INPUT?
- front-hu: A uniq [OPTION]... [INPUT [OUTPUT]] szintaxisban megadható az OUTPUT INPUT nélkül?
- back-en: No. The brackets are nested: OUTPUT is optional only inside the optional INPUT.
- back-hu: Nem. A zárójelek egymásba ágyazottak: az OUTPUT csak az (opcionális) INPUT-tal együtt adható meg.

## help-man-headings
- front-en: Which man page heading holds ready-to-use recipes, and which one lists related configuration files?
- front-hu: Melyik man-oldal fejezet tartalmaz kész recepteket, és melyik sorolja fel a kapcsolódó konfigurációs fájlokat?
- back-en: EXAMPLES (recipes); FILES (related files).
- back-hu: EXAMPLES (receptek); FILES (kapcsolódó fájlok).

## help-man-sections
- front-en: What do man sections 1, 5 and 8 contain?
- front-hu: Mit tartalmaz a man 1-es, 5-ös és 8-as szekciója?
- back-en: 1 user commands · 5 file formats and conventions (e.g. /etc/passwd) · 8 system administration commands
- back-hu: 1 felhasználói parancsok · 5 fájlformátumok és konvenciók (pl. /etc/passwd) · 8 rendszeradminisztrációs parancsok

## help-man-sections (2)
- front-en: How do you open the man page of the write system call instead of the write command?
- front-hu: Hogyan nyitod meg a write rendszerhívás man oldalát a write parancs helyett?
- back-en: man 2 write (section 2 = system calls; man shows the lowest section by default).
- back-hu: man 2 write (a 2-es szekció a rendszerhívásoké; a man alapból a legkisebb szekciót mutatja).

## help-man-k
- front-en: What does man -k search, and why may it return nothing on a fresh system?
- front-hu: Miben keres a man -k, és miért lehet, hogy frissen telepített rendszeren semmit sem talál?
- back-en: The NAME sections of all man pages. It needs the index built by mandb (refreshed daily by cron via man-db-cron, or run mandb as root).
- back-hu: Az összes man oldal NAME részében. A mandb által épített index kell hozzá (ezt naponta a cron frissíti a man-db-cron csomaggal, vagy futtasd rootként a mandb-t).

## help-less
- front-en: In less (and man), how do you search forward, go to the next / previous match, and quit?
- front-hu: A less-ben (és a man-ben) hogyan keresel előre, hogyan lépsz a következő / előző találatra, és hogyan lépsz ki?
- back-en: /text searches forward · n next match · N backward · q quits (h shows help)
- back-hu: /szöveg előre keres · n következő találat · N visszafelé · q kilép (h súgó)

## help-other-sources
- front-en: Name three help sources besides man and --help.
- front-hu: Nevezz meg három súgóforrást a man és a --help mellett!
- back-en: info (GNU hypertext help; info package not installed by default), /usr/share/doc/<package>, and the Red Hat documentation (docs.redhat.com, available in the exam).
- back-hu: info (GNU hipertext súgó; az info csomag alapból nincs telepítve), /usr/share/doc/<csomag> és a Red Hat dokumentáció (docs.redhat.com, a vizsgán is elérhető).

## fhs-usr
- front-en: In RHEL 10, what are /bin, /sbin, /lib and /lib64?
- front-hu: Mik a RHEL 10-ben a /bin, /sbin, /lib és /lib64 könyvtárak?
- back-en: Symbolic links to usr/bin, usr/sbin, usr/lib and usr/lib64.
- back-hu: Szimbolikus linkek a usr/bin, usr/sbin, usr/lib és usr/lib64 könyvtárakra.

## fhs-etc-home-root
- front-en: Why is root's home directory /root and not under /home?
- front-hu: Miért a /root a root saját könyvtára, és miért nem a /home alatt van?
- back-en: So the administrator can still log in and work if /home (often a separate or network file system) cannot be mounted.
- back-hu: Hogy az adminisztrátor akkor is be tudjon lépni és dolgozni, ha a /home (gyakran külön vagy hálózati fájlrendszer) nem csatolható.

## fhs-var-tmp-run
- front-en: Which survive a reboot: /tmp, /var/tmp, /run?
- front-hu: Melyik éli túl az újraindítást: /tmp, /var/tmp, /run?
- back-en: Only /var/tmp. /tmp is flushed at every reboot and /run holds runtime data that does not survive a reboot.
- back-hu: Csak a /var/tmp. A /tmp minden újraindításkor kiürül, a /run pedig futásidejű adatokat tárol, amelyek nem élik túl az újraindítást.

## fhs-kernel-dirs
- front-en: What are /proc and /sys?
- front-hu: Mi a /proc és a /sys?
- back-en: Virtual file systems that show kernel structures in memory (nothing stored on disk) — a kind of kernel API.
- back-hu: Virtuális fájlrendszerek, amelyek a kernel memóriában lévő struktúráit mutatják (semmi sincs a lemezen) – egyfajta kernel API.

## fhs-kernel-dirs (2)
- front-en: What do /dev and /boot contain?
- front-hu: Mit tartalmaz a /dev és a /boot?
- back-en: /dev: device nodes (pseudo file system managed by the kernel). /boot: the Linux kernel and bootloader, usually on a separate partition.
- back-hu: /dev: eszközfájlok (a kernel által kezelt pszeudo-fájlrendszer). /boot: a Linux kernel és a rendszerbetöltő, általában külön partíción.

## fhs-media-opt
- front-en: What are /media, /mnt, /opt and /srv meant for?
- front-hu: Mire valók a /media, /mnt, /opt és /srv könyvtárak?
- back-en: /media removable devices · /mnt temporary mounts · /opt third-party packages · /srv server data
- back-hu: /media cserélhető eszközök · /mnt ideiglenes csatolások · /opt külső csomagok · /srv szerveradatok

## fhs-basics
- front-en: You mount a file system on a directory that already contains files. What happens to them?
- front-hu: Egy fájlrendszert olyan könyvtárba csatolsz, amelyben már vannak fájlok. Mi lesz velük?
- back-en: They are hidden (not deleted) until the file system is unmounted.
- back-hu: Rejtve maradnak (nem törlődnek), amíg a fájlrendszert le nem választod.

## fhs-basics (2)
- front-en: What makes a file "hidden" in Linux, and is it a security feature?
- front-hu: Mitől „rejtett” egy fájl Linuxon, és ez biztonsági funkció?
- back-en: Its name starts with a dot. No — tools just don't show it by default (ls -a shows it).
- back-hu: A neve ponttal kezdődik. Nem – az eszközök csak alapból nem mutatják (ls -a megmutatja).

## fhs-paths
- front-en: What do ., .., ~ and ~andrey refer to?
- front-hu: Mire utal a ., a .., a ~ és a ~andrey?
- back-en: Current directory · parent directory · your home directory · the home directory of user andrey
- back-hu: Aktuális könyvtár · szülőkönyvtár · a saját könyvtárad · az andrey felhasználó saját könyvtára

## files-pwd-cd
- front-en: What do cd - and cd (with no argument) do?
- front-hu: Mit csinál a cd - és az argumentum nélküli cd?
- back-en: cd - returns to the previous working directory; cd alone goes to your home directory.
- back-hu: A cd - visszalép az előző munkakönyvtárba; a cd magában a saját könyvtáradba visz.

## files-ls-options
- front-en: How do you show the permissions of the directory Desktop itself instead of its content?
- front-hu: Hogyan nézed meg magának a Desktop könyvtárnak a jogosultságait a tartalma helyett?
- back-en: ls -ld Desktop/ (-d lists the directory itself).
- back-hu: ls -ld Desktop/ (a -d magát a könyvtárat listázza).

## files-ls-options (2)
- front-en: What do ls -a, ls -h, ls -i and tree -L 2 do?
- front-hu: Mit csinál az ls -a, az ls -h, az ls -i és a tree -L 2?
- back-en: -a includes hidden files · -h human-readable sizes · -i inode numbers · tree -L 2 draws the tree two levels deep
- back-hu: -a a rejtett fájlokat is mutatja · -h olvasható méretek · -i inode-számok · a tree -L 2 két szint mélységig rajzolja a fát

## files-ls-long
- front-en: List the seven columns of ls -l.
- front-hu: Sorold fel az ls -l hét oszlopát!
- back-en: Type + permissions · number of hard links · owner · group · size · modification time · name
- back-hu: Típus + jogosultságok · hard linkek száma · tulajdonos · csoport · méret · módosítás ideje · név

## files-ls-long (2)
- front-en: What do the first characters d, -, l, c and b mean in ls -l?
- front-hu: Mit jelent az ls -l első karaktereként a d, -, l, c és b?
- back-en: d directory · - regular file · l symbolic link · c character device · b block device
- back-hu: d könyvtár · - normál fájl · l szimbolikus link · c karakteres eszköz · b blokkos eszköz

## files-ls-long (3)
- front-en: Why does an empty directory show a link count of 2?
- front-hu: Miért 2 egy üres könyvtár linkszáma?
- back-en: Because of its entry in the parent directory plus its own "." entry ("." and ".." exist in every directory).
- back-hu: A szülőkönyvtárbeli bejegyzése és a saját „.” bejegyzése miatt (minden könyvtárban van „.” és „..”).

## files-globbing
- front-en: What do ?, *, [ABCD] and [^ABCD] match in a file name?
- front-hu: Mire illeszkedik egy fájlnévben a ?, a *, az [ABCD] és a [^ABCD]?
- back-en: ? exactly one character · * any string, also empty · [ABCD] one character from the list · [^ABCD] one character not in the list
- back-hu: ? pontosan egy karakter · * bármilyen szöveg, akár üres is · [ABCD] egy karakter a listából · [^ABCD] egy, a listában nem szereplő karakter

## files-brace-mkdir-touch
- front-en: What does touch file{A,B}.txt file{0..2}.txt create?
- front-hu: Mit hoz létre a touch file{A,B}.txt file{0..2}.txt?
- back-en: Five empty files: fileA.txt, fileB.txt, file0.txt, file1.txt, file2.txt (brace expansion).
- back-hu: Öt üres fájlt: fileA.txt, fileB.txt, file0.txt, file1.txt, file2.txt (kapcsos zárójeles kifejtés).

## files-brace-mkdir-touch (2)
- front-en: What does the -p option of mkdir do?
- front-hu: Mit csinál az mkdir -p kapcsolója?
- back-en: Creates missing parent directories too (mkdir -p backup/daily).
- back-hu: A hiányzó szülőkönyvtárakat is létrehozza (mkdir -p backup/daily).

## files-cp-mv
- front-en: Which needs -r to handle a directory: cp or mv?
- front-hu: Melyiknek kell -r egy könyvtár kezeléséhez: a cp-nek vagy az mv-nek?
- back-en: cp (cp -r copies recursively). mv moves a whole directory without -r.
- back-hu: A cp-nek (cp -r rekurzívan másol). Az mv -r nélkül is áthelyez egy teljes könyvtárat.

## files-cp-mv (2)
- front-en: What do the -i and -f options of cp, mv and rm mean?
- front-hu: Mit jelent a cp, mv és rm -i és -f kapcsolója?
- back-en: -i interactive: ask before overwriting/removing. -f force: never ask.
- back-hu: -i interaktív: felülírás/törlés előtt kérdez. -f force: soha nem kérdez.

## files-rm-rmdir
- front-en: How do you delete a non-empty directory, and what can rmdir delete?
- front-hu: Hogyan törölsz egy nem üres könyvtárat, és mit tud törölni az rmdir?
- back-en: rm -r directory/. rmdir deletes only empty directories.
- back-hu: rm -r könyvtár/. Az rmdir csak üres könyvtárat töröl.

## files-dd-du
- front-en: In dd if=/dev/urandom of=file1.txt bs=1M count=1, what are if, of, bs and count?
- front-hu: A dd if=/dev/urandom of=file1.txt bs=1M count=1 parancsban mi az if, of, bs és count?
- back-en: if input file · of output file · bs block size · count number of blocks (one 1 MiB block of random data)
- back-hu: if bemeneti fájl · of kimeneti fájl · bs blokkméret · count blokkok száma (egy 1 MiB-os véletlen adatblokk)

## files-dd-du (2)
- front-en: Which command estimates the disk space used by a directory, in human-readable units?
- front-hu: Melyik parancs becsli meg egy könyvtár lemezhasználatát olvasható mértékegységekben?
- back-en: du -h
- back-hu: du -h

## files-inode
- front-en: What does an inode store, and what does it not store?
- front-hu: Mit tárol az inode, és mit nem?
- back-en: Metadata: permissions, ownership, timestamps and where the data is on disk. Not the file name — names are directory entries.
- back-hu: Metaadatokat: jogosultságok, tulajdonos, időbélyegek, és hol vannak az adatok a lemezen. A fájlnevet nem – a nevek könyvtárbejegyzések.

## files-hard-links
- front-en: file1.txt and file3.txt are hard links. You delete file1.txt. What happens to the data?
- front-hu: A file1.txt és a file3.txt hard linkek. Törlöd a file1.txt-t. Mi lesz az adattal?
- back-en: Nothing — the link count drops from 2 to 1 and the data stays available through file3.txt. It is freed only when the count reaches 0.
- back-hu: Semmi – a linkszám 2-ről 1-re csökken, az adat a file3.txt-n keresztül megmarad. Csak akkor szabadul fel, ha a linkszám 0 lesz.

## files-hard-links (2)
- front-en: What are the two limitations of hard links?
- front-hu: Mi a hard linkek két korlátja?
- back-en: They work only within one file system and only for files (not directories).
- back-hu: Csak egy fájlrendszeren belül és csak fájlokra (könyvtárakra nem) működnek.

## files-hard-links (3)
- front-en: How do you find all hard links of file1.txt under /home?
- front-hu: Hogyan találod meg a file1.txt összes hard linkjét a /home alatt?
- back-en: find /home -samefile file1.txt (or find /home -inum <inode number>).
- back-hu: find /home -samefile file1.txt (vagy find /home -inum <inode-szám>).

## files-symlinks
- front-en: How do symbolic links differ from hard links?
- front-hu: Miben különböznek a szimbolikus linkek a hard linkektől?
- back-en: A symlink (ln -s) is its own file of type l with its own inode; it can point to directories and across file systems, and breaks if the target is deleted.
- back-hu: A szimbolikus link (ln -s) saját, l típusú fájl saját inode-dal; mutathat könyvtárra és más fájlrendszerre, és eltörik, ha a célt törlik.

## files-symlinks (2)
- front-en: What is the size of a symbolic link in ls -l?
- front-hu: Mekkora egy szimbolikus link mérete az ls -l kimenetében?
- back-en: The number of characters of the target path (backup → 6, /home/user/myfiles/backup → 25).
- back-hu: A célútvonal karaktereinek száma (backup → 6, /home/user/myfiles/backup → 25).

## perms-ownership
- front-en: ls -l shows a number instead of the owner's name. Why?
- front-hu: Az ls -l név helyett számot mutat tulajdonosként. Miért?
- back-en: The UID has no entry in /etc/passwd — e.g. the user was deleted, or the file system is remote without a matching local user.
- back-hu: Az UID-hoz nincs bejegyzés az /etc/passwd-ben – pl. törölték a felhasználót, vagy távoli fájlrendszerről van szó, és nincs megfelelő helyi felhasználó.

## perms-check-order
- front-en: In which order does Linux pick the permission set for a process?
- front-hu: Milyen sorrendben választja ki a Linux egy folyamatra érvényes jogosultsághalmazt?
- back-en: UID matches owner → user permissions; else a GID matches the file's group → group permissions; else others. Only the first match applies.
- back-hu: UID egyezik a tulajdonossal → user jogok; különben ha egy GID egyezik a fájl csoportjával → group jogok; egyébként others. Csak az első egyezés számít.

## perms-rwx
- front-en: What do r, w and x allow on a directory?
- front-hu: Mit engedélyez az r, a w és az x egy könyvtáron?
- back-en: r list its files · w change its content (create, delete, rename entries) · x access entries (cd into it, long listing)
- back-hu: r a fájlok listázása · w a tartalom módosítása (bejegyzések létrehozása, törlése, átnevezése) · x a bejegyzések elérése (cd bele, hosszú listázás)

## perms-chmod-symbolic
- front-en: A file has rw-r--r--. What are its permissions after chmod ug+x,o-rw file?
- front-hu: Egy fájl joga rw-r--r--. Mi lesz a chmod ug+x,o-rw file után?
- back-en: rwxr-x---
- back-hu: rwxr-x---

## perms-chmod-symbolic (2)
- front-en: In chmod symbolic mode, what does = do, and who is affected if you leave out u/g/o/a?
- front-hu: A chmod szimbolikus módjában mit csinál az =, és kire vonatkozik, ha elhagyod az u/g/o/a részt?
- back-en: = sets the permissions exactly. Without u/g/o/a, a (all) is assumed.
- back-hu: Az = pontosan beállítja a jogokat. Ha elhagyod az u/g/o/a részt, a (mindenki) az alapértelmezés.

## perms-chmod-octal
- front-en: Which octal mode gives rw-r-xr--?
- front-hu: Melyik oktális mód adja az rw-r-xr-- jogot?
- back-en: 654 (rw- = 4+2, r-x = 4+1, r-- = 4)
- back-hu: 654 (rw- = 4+2, r-x = 4+1, r-- = 4)
- figure: ![Octal (numeric) permissions: chmod 654 | Oktális (numerikus) jogosultságok: chmod 654](figures/p0041-x146.jpg)

## perms-umask
- front-en: With umask 0022, what permissions do new files and directories get?
- front-hu: 0022-es umaskkal milyen jogot kapnak az új fájlok és könyvtárak?
- back-en: Files 644 (rw-r--r--, from base 666); directories 755 (rwxr-xr-x, from base 777).
- back-hu: Fájlok 644 (rw-r--r--, a 666-os alapból); könyvtárak 755 (rwxr-xr-x, a 777-es alapból).

## perms-umask (2)
- front-en: How long does a umask set with the umask command last?
- front-hu: Meddig érvényes az umask paranccsal beállított umask?
- back-en: Only until the current shell session ends; the default comes from shell configuration files.
- back-hu: Csak az aktuális shell-munkamenet végéig; az alapértéket a shell konfigurációs fájljai adják.

## perms-chown-chgrp
- front-en: Who can run chown, and what can a file's owner do with chgrp?
- front-hu: Ki futtathatja a chownt, és mit tehet a fájl tulajdonosa a chgrp-vel?
- back-en: chown needs root. The owner can use chgrp to change the file's group, but only to a group they belong to.
- back-hu: A chown root jogot igényel. A tulajdonos a chgrp-vel megváltoztathatja a fájl csoportját, de csak olyanra, amelynek ő is tagja.

## text-std-streams
- front-en: What are the file descriptor numbers of STDIN, STDOUT and STDERR, and where are they connected by default?
- front-hu: Mi a STDIN, a STDOUT és a STDERR fájlleíró-száma, és alapból hová kapcsolódnak?
- back-en: STDIN 0 (keyboard), STDOUT 1 and STDERR 2 (both the terminal screen).
- back-hu: STDIN 0 (billentyűzet), STDOUT 1 és STDERR 2 (mindkettő a terminál).
- figure: ![Standard input, output and error channels | Szabványos bemenet, kimenet és hibakimenet](figures/p0043-x156.jpg)

## text-redirect-out
- front-en: How do you run find /etc -name passwd and hide its "Permission denied" errors?
- front-hu: Hogyan futtatod a find /etc -name passwd parancsot úgy, hogy a „Permission denied” hibák ne látszódjanak?
- back-en: find /etc -name passwd 2> /dev/null
- back-hu: find /etc -name passwd 2> /dev/null

## text-redirect-out (2)
- front-en: What is the difference between > and >>?
- front-hu: Mi a különbség a > és a >> között?
- back-en: > overwrites the file with STDOUT; >> appends to it.
- back-hu: A > felülírja a fájlt a STDOUT-tal; a >> hozzáfűz.

## text-redirect-both-in
- front-en: Which operator sends both STDOUT and STDERR to a file, and which one appends both?
- front-hu: Melyik operátor irányítja a STDOUT-ot és a STDERR-t is fájlba, és melyik fűzi hozzá mindkettőt?
- back-en: &> (overwrite) and &>> (append).
- back-hu: &> (felülírás) és &>> (hozzáfűzés).

## text-pipes-tee
- front-en: What does tee do in cat /etc/passwd | tee before.txt | grep server?
- front-hu: Mit csinál a tee a cat /etc/passwd | tee before.txt | grep server parancsban?
- back-en: It writes its input to before.txt and passes it on to STDOUT (to grep) at the same time — saving the intermediate result.
- back-hu: A bemenetét a before.txt-be írja, és közben továbbadja a STDOUT-ra (a grepnek) – így elmenti a közbülső eredményt.
- figure: ![Piping: cat /etc/passwd \| grep server | Pipe: cat /etc/passwd \| grep server](figures/p0045-x159.jpg)

## text-pipes-tee (2)
- front-en: Which stream does a pipe pass to the next command?
- front-hu: Melyik adatfolyamot adja tovább a pipe a következő parancsnak?
- back-en: Only STDOUT (it becomes the next command's STDIN); STDERR still goes to the terminal.
- back-hu: Csak a STDOUT-ot (ez lesz a következő parancs STDIN-je); a STDERR továbbra is a terminálra megy.

## text-head-tail
- front-en: How many lines do head and tail print by default, and how do you print the last 5 lines of /etc/passwd?
- front-hu: Hány sort ír ki alapból a head és a tail, és hogyan írod ki az /etc/passwd utolsó 5 sorát?
- back-en: 10 lines; tail -n 5 /etc/passwd
- back-hu: 10 sort; tail -n 5 /etc/passwd

## text-cut-wc
- front-en: Which command prints the user name and UID (fields 1 and 3) of every line in /etc/passwd?
- front-hu: Melyik parancs írja ki az /etc/passwd minden sorából a felhasználónevet és az UID-t (1. és 3. mező)?
- back-en: cut -d: -f1,3 /etc/passwd
- back-hu: cut -d: -f1,3 /etc/passwd

## text-cut-wc (2)
- front-en: What does wc count?
- front-hu: Mit számol meg a wc?
- back-en: Lines, words and bytes of each file (or of STDIN).
- back-hu: A fájlok (vagy a STDIN) sorait, szavait és bájtjait.

## text-sort-uniq
- front-en: Why is uniq usually used after sort?
- front-hu: Miért használjuk a uniq-ot általában a sort után?
- back-en: uniq only detects adjacent repeated lines; sorting puts duplicates next to each other.
- back-hu: A uniq csak az egymás melletti ismétlődő sorokat veszi észre; a rendezés egymás mellé teszi az ismétlődéseket.

## text-diff-patch
- front-en: How do you create a patch file with diff and apply it with patch?
- front-hu: Hogyan készítesz patchfájlt a diff-fel, és hogyan alkalmazod a patch-csel?
- back-en: diff -u original.txt modified.txt > patchfile, then patch original.txt < patchfile
- back-hu: diff -u original.txt modified.txt > patchfile, majd patch original.txt < patchfile

## regex-grep
- front-en: What do grep -i, -v and -r do?
- front-hu: Mit csinál a grep -i, -v és -r kapcsolója?
- back-en: -i ignore case · -v show non-matching lines · -r search recursively
- back-hu: -i nem különbözteti meg a kis- és nagybetűt · -v a nem illeszkedő sorokat mutatja · -r rekurzívan keres

## regex-anchors
- front-en: What does ^ mean at the start of a regex, and what does it mean inside [ ]?
- front-hu: Mit jelent a ^ a reguláris kifejezés elején, és mit a [ ] belsejében?
- back-en: At the start: beginning of the line. Inside brackets ([^a-z]): negation — any character not in the set.
- back-hu: Az elején: a sor eleje. Szögletes zárójelben ([^a-z]): tagadás – bármely karakter, ami nincs a halmazban.

## regex-anchors (2)
- front-en: Which grep command prints the lines that start with a or A?
- front-hu: Melyik grep parancs írja ki az a vagy A betűvel kezdődő sorokat?
- back-en: grep ^[aA] file
- back-hu: grep ^[aA] file

## regex-classes
- front-en: Which grep pattern matches lines ending with a digit?
- front-hu: Melyik grep minta illeszkedik a számjegyre végződő sorokra?
- back-en: [[:digit:]]$ — a character class plus the end-of-line anchor.
- back-hu: [[:digit:]]$ – karakterosztály és a sorvége-horgony.

## regex-multipliers
- front-en: What do the regex multipliers *, + and ? mean?
- front-hu: Mit jelent a *, a + és a ? ismétlésjelző a reguláris kifejezésekben?
- back-en: * zero or more · + one or more · ? zero or one — of the preceding character.
- back-hu: * nulla vagy több · + egy vagy több · ? nulla vagy egy – az előttük álló karakterből.

## regex-multipliers (2)
- front-en: What do \{n\} and \{n,\} mean, and how do you use +, ? and {n} without backslashes?
- front-hu: Mit jelent a \{n\} és a \{n,\}, és hogyan használod a +, ? és {n} jelet visszaperjel nélkül?
- back-en: Exactly n / n or more of the preceding character. Use grep -E (extended regex).
- back-hu: Pontosan n / legalább n az előttük álló karakterből. A grep -E (kiterjesztett regex) kell hozzá.

## regex-alternation
- front-en: What do \b and \B match?
- front-hu: Mire illeszkedik a \b és a \B?
- back-en: \b a word boundary (between a word and a non-word character); \B a position that is not a word boundary.
- back-hu: A \b szóhatárra (szókarakter és nem szókarakter között); a \B olyan pozícióra, amely nem szóhatár.

## archive-vs-compression
- front-en: What is the difference between archiving and compression?
- front-hu: Mi a különbség az archiválás és a tömörítés között?
- back-en: Archiving puts files and their metadata into a single file without reducing size; compression applies size-reduction algorithms.
- back-hu: Az archiválás a fájlokat metaadataikkal együtt egyetlen fájlba gyűjti méretcsökkentés nélkül; a tömörítés méretcsökkentő algoritmust alkalmaz.

## archive-tar-basics
- front-en: Which tar commands create, list and extract test.tar?
- front-hu: Melyik tar parancsok hozzák létre, listázzák és bontják ki a test.tar-t?
- back-en: tar -cvf test.tar dir/ · tar -tvf test.tar · tar -xvf test.tar
- back-hu: tar -cvf test.tar könyvtár/ · tar -tvf test.tar · tar -xvf test.tar

## archive-tar-compression
- front-en: Which tar options select gzip, bzip2 and xz compression?
- front-hu: Melyik tar kapcsoló választja a gzip, a bzip2 és az xz tömörítést?
- back-en: -z gzip (.tar.gz) · -j bzip2 (.tar.bz2) · -J xz (.tar.xz)
- back-hu: -z gzip (.tar.gz) · -j bzip2 (.tar.bz2) · -J xz (.tar.xz)

## archive-uncompress
- front-en: What happens to test.tar.gz when you run gunzip test.tar.gz, and when does it fail?
- front-hu: Mi lesz a test.tar.gz-vel a gunzip test.tar.gz után, és mikor hibázik?
- back-en: It is replaced by test.tar (the compressed file is deleted). It fails if test.tar already exists.
- back-hu: Helyére a test.tar kerül (a tömörített fájl törlődik). Hibával leáll, ha a test.tar már létezik.

## archive-for-loop
- front-en: Write a Bash loop that runs echo for the numbers 1 to 5.
- front-hu: Írj egy Bash ciklust, amely 1-től 5-ig minden számra lefuttatja az echo-t!
- back-en: for i in {1..5}; do echo $i; done
- back-hu: for i in {1..5}; do echo $i; done
