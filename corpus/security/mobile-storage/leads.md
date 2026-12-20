# Pistes et cas voisins exclus

Consultation 2026-12-20 ; ne comptent pas dans les 33 fiches. Les rapports d'utilisateurs ne sont pas des avis validés; distinguer comportement attendu et défaut.

- [Taskwarrior Flutter #645](https://github.com/CCExtractor/taskwarrior-flutter/issues/645): utilisateur signale fichiers de profil contenant client secret, SharedPreferences ne contient que le chemin; absence de confirmation/correctif dans source consultée. Examiner source et versions avant promotion.
- [flutter_secure_storage #1043](https://github.com/juliansteenbakker/flutter_secure_storage/issues/1043): pertes signalées lors de migration 9.3.0→10.0.0, portefeuille autocustodial; cause exacte, versions et fix non établis. Ne pas supposer que legacy encryptedSharedPreferences=false stockait en clair.
- [#912](https://github.com/juliansteenbakker/flutter_secure_storage/issues/912): échec readAll/deleteAll après 9.2.4→10.0.0-beta.4, signalé par utilisateur; examiner migration effective et correction.
- [#619](https://github.com/juliansteenbakker/flutter_secure_storage/issues/619): utilisateur rapporte suppression trop large en Web; distinct du correctif Android PR #1266; confirmer versions et correctif avant de compter. 
- [#947](https://github.com/juliansteenbakker/flutter_secure_storage/issues/947): un fichier XML visible sur appareil rooté ne prouve pas une valeur lisible ni un contournement de la protection. 
- [#917](https://github.com/juliansteenbakker/flutter_secure_storage/issues/917): signalement iOS ; pas de conclusion à partir du titre ou extraction sur appareil compromis.
- [Firebase FCM #7339](https://github.com/firebase/firebase-android-sdk/issues/7339): revendication sur préférences; mainteneur distingue token d'enregistrement et authentification du serveur. Un identifiant push n'est pas nécessairement un credential permettant l'envoi.
- [Element X Android GHSA-42h8-mgpm-8gwv](https://github.com/element-hq/element-x-android/security/advisories/GHSA-42h8-mgpm-8gwv): fuite de clé de backup vers serveur de logs, principalement exposition externe/crypto plutôt que stockage local. 
- [Nextcloud Android CVE-2026-144660](https://github.com/advisories/GHSA-v4v6-gvv3-3pg8): erreur de champ de mise à jour du mot de passe de partage, non défaut local de persistance.
- Plusieurs résultats NVD n'ont retourné aucun contenu utile; non comptés. Ne pas promouvoir les titres, ni compter comme faits les laboratoires OWASP.
