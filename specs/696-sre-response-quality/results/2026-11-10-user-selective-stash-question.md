# User asks simpler stash-based legacy recovery — proposal, no execution

User exact:
> mmm, no se podría hacer un stash de lo que hay ahora, recuperar todo el commit  f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e y empezar a probar?

Answer/design facts:
- YES selective gitstash is a viable alternative to13filemanualquarantine+98scopedrestore; needsownexecuting-sessionauthorization/newexactassignmentbeforeexecution. ThisquestionisnotexecutionandstashcreatesGitobjects/refswrites, unlikeT141prep.
- CurrentHEADalreadyf42, so stashmanagedchangesreturnsfunctionallegacyownedcode toHEAD; noHEAD~1/reset/checkoutneeded. Otherunrelateddirtyworkshouldremain, so notpromisewholerepoclean.
- MustuseEXPLICIT111managedpaths=98tracked+13new, with include-untracked restrictedto thatpathspec; no globalstash-u/-a. Global-u couldcapture/remove .env,otheragentsuntrackedDB/pilots/userwork; globaltrackedstashwouldalsoaffectprotectedrootREADME. Don'tread/copythese topreparesafevariant.
- Stash ALSO createslocalGitcommitobjects andrefs/stash; no branchcommit/pushbyitself. Needexplicitexceptionforstashinternalrefs/commits, neverclaimnoGitobjectsanywhere. No drop/pop/clear ormanipulatehostcheckpointrefs.
- Existing236package remainsimmutableindependent(sourcecopy,samePVC)backup; don'treplaceitbyblindtrust instashretention. FutureoperationrecordsfullstashSHA/message/pathchangeproof; restoreactive111scopeonly, verify98f42blobs/13nativeabsent/protectedfiles/index/HEAD. Stoponhashdrift/collision/servicerunningissue. Futurebringback viaapplywithreview, notautomaticpop/drop.
- Source/evaluatorvalidationafterrestore remainsguardedofflinefakes/explicitpermission, services/realDB/models/packages notimplicit. Userwantsoldstacktested, notmore nativecode.

Actualread-onlytoolcheck: Git2.47.3; gitstash-h lists include-untracked +pathspec-from-file/pathspec-file-nul support, expectedhelp exit129. NO stash/restore/ref/index/commit/test/service operationexecuted. OriginalT142scoperestorepermissionisstillpending; stashvariantrequiresitsownexplicitlocaluserchoice/permission. Do notsilentlyreinterpretpriorno-ref/no-commit clause asstashauthorized.
