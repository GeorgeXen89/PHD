📁 Φάκελος: McMasterDownloader

Σκοπός: Περιέχει την υλοποίηση του εργαλείου που:
1. Αναγνωρίζει ISO βίδες με βάση γεωμετρικά χαρακτηριστικά (⌀, βήμα, μήκος).
2. Τις αντιστοιχεί με part numbers από τη βάση δεδομένων McMaster-Carr.
3. Παρέχει σύνδεσμο για λήψη του CAD αρχείου (.STEP).

Χρησιμοποιείται στο διδακτορικό ως κρίσιμο στάδιο της αλυσίδας "Point Cloud → Recognition → Matching → CAD Export".

📦 Περιεχόμενα:

McMasterDownloader/
    McMasterDownloader/
        .gitignore
        chromedriver.exe
        lookup_screw.py
        mcmaster_open_url.py
        README.md
        requirements.txt
        .git/
            COMMIT_EDITMSG
            config
            description
            HEAD
            index
            hooks/
                applypatch-msg.sample
                commit-msg.sample
                fsmonitor-watchman.sample
                post-update.sample
                pre-applypatch.sample
                pre-commit.sample
                pre-merge-commit.sample
                pre-push.sample
                pre-rebase.sample
                pre-receive.sample
                prepare-commit-msg.sample
                push-to-checkout.sample
                sendemail-validate.sample
                update.sample
            info/
                exclude
            logs/
                HEAD
                refs/
                    heads/
                        main
                    remotes/
                        origin/
                            main
            objects/
                14/
                    11a4a0b5ab886adfb744e685d150151ab10023
                28/
                    9e4dfba474971d444271517983d6df65f3bc64
                2d/
                    d7a1d4dab985222338ea916b24730b7abf898d
                31/
                    9fc43f45ff489da6ef4bfd2952f176ad5d6e6e
                48/
                    237f9ab73b0a0403850d79d3b7b262e6cffa48
                55/
                    aa797920a0a276fb29ca130a1e2cc4b3c9c97d
                57/
                    5502e011db873b7207aca79300b2a6a9277cf6
                5d/
                    a0d0042b251fcd764be574c03a59b6b2ec36c4
                85/
                    6176cf840062820b0b3560c00ce41c8fc6e5ca
                96/
                    f48e758a6e97683b307f47e59b29c31a133ad6
                a9/
                    c0ab17731978d58c73186da7c3c74a783e24ec
                db/
                    41432ef8d7905d05b25db512f31c0e0893046e
                info/
                pack/
            refs/
                heads/
                    main
                remotes/
                    origin/
                        main
                tags/
        data/
            iso_screw_dimensions_with_mcmaster.csv
        downloads/