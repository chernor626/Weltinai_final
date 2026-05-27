"""
Weltinai Transfer System – Translation Dictionaries
Supported languages: 'en' (English), 'fr' (French)
"""

TRANSLATIONS = {
    "en": {
        # ── Transfer Header ────────────────────────────────────────────────
        "transfer_header": "Weltinai Finance Transfer Control System",
        "transfer_subheader": "USD received • RMB paid • automatic conversion • protected delete",
        
        # ── Top Cards ───────────────────────────────────────────────────────
        "total_customers": "Total Customers",
        "we_owe_holding": "We Owe / Holding",
        "customers_owe_company": "Customers Owe Company",
        "total_paid_suppliers": "Total Paid To Suppliers",
        
        # ── Tabs ────────────────────────────────────────────────────────────
        "dashboard": "Dashboard",
        "add_record": "Add New Record",
        "customer_details": "Customer Full Details",
        "statement": "Statement / PDF",
        "data_backup": "Data / Backup",
        
        # ── Dashboard ───────────────────────────────────────────────────────
        "advanced_dashboard": "Advanced Customer Dashboard",
        "rate_notice": "Rate is optional. If you enter RMB without rate, the system saves the RMB amount only. If you enter a rate, it also converts that RMB to USD and updates the USD balance.",
        "search_customer": "Search customer...",
        "optional_rate": "Optional display rate for RMB balance",
        "no_customer": "No customer yet. Click Add New Record and save a transaction.",
        
        # ── Add Record ──────────────────────────────────────────────────────
        "customer_name": "Customer Name",
        "date": "Date",
        "currency_entering": "Currency You Are Entering",
        "transaction_type": "Transaction Type",
        "type_received": "Money Received From Customer",
        "type_paid_balance": "Payment Made For Customer From Balance",
        "type_paid_credit": "Payment Made For Customer On Credit",
        "type_refund": "Refund / Returned To Customer",
        "type_plus": "Correction Plus",
        "type_minus": "Correction Minus",
        "amount": "Amount",
        "rate_rmb": "Rate RMB per $1",
        "rate_placeholder": "Optional, example: 6.80",
        "usd_value": "USD Value",
        "rmb_value": "RMB Value",
        "usd_note": "If no rate is entered for RMB, USD value stays $0.00.",
        "rmb_note": "RMB records can be saved without rate, but USD balance needs a rate to convert it.",
        "rmb_payment_notice": "For RMB payments that should reduce a USD balance, enter the rate. Example: ¥21,235.50 at 6.77 = $3,136.71 deducted.",
        "paid_to": "Paid To / Supplier",
        "paid_to_placeholder": "Supplier or receiver name",
        "reference": "Reference",
        "reference_placeholder": "SWIFT / PI / Invoice number",
        "notes": "Notes",
        "details_placeholder": "Details",
        "save_record": "Save Record",
        "clear": "Clear",
        
        # ── Recent Records ──────────────────────────────────────────────────
        "recent_records": "Recent Records",
        "entered": "Entered",
        "rate": "Rate",
        "type": "Type",
        "edit": "Edit",
        "delete": "Delete",
        
        # ── Customer Details ────────────────────────────────────────────────
        "type_customer_name": "Type customer name...",
        "no_customer_found": "No customer found.",
        "balance_usd": "Balance USD",
        "balance_rmb": "Balance RMB",
        "total_received": "Total Received",
        "total_paid": "Total Paid",
        "full_details": "Full Details",
        
        # ── Statement ───────────────────────────────────────────────────────
        "customer_statement": "Customer Statement",
        "generate_statement": "Generate Statement",
        "print_pdf": "Print / Save PDF",
        "statement_title": "Statement",
        "running_usd": "Running USD",
        "running_rmb": "Running RMB",
        "currency": "Currency",
        "all": "ALL",
        
        # ── Backup ──────────────────────────────────────────────────────────
        "backup_export": "Backup / Export",
        "export_csv": "Export Excel CSV",
        "download_backup": "Download Backup",
        "delete_all": "Delete All Data",
        "delete_notice": "Delete now requires password. Your saved records are not removed by this update.",
        "import_backup": "Import Backup",
        "imported_success": "Backup imported.",
        "invalid_backup": "Invalid backup file.",
        
        # ── Edit Modal ──────────────────────────────────────────────────────
        "edit_settle": "Edit / Settle Credit Transaction",
        "edit_description": "Use this when a credit payment is later paid back by the customer. Choose whether the repayment was made in USD or RMB.",
        "optional": "Optional",
        "structured_credit": "Structured credit settlement",
        "credit_description": "This part appears only for credit payments. Use it to attach how the credit was paid. It stays inside the credit record.",
        "customer_paid_back_currency": "Customer Paid Back Currency",
        "customer_paid_back_amount": "Customer Paid Back Amount",
        "amount_received": "Amount received",
        "repayment_usd": "Repayment USD Value",
        "repayment_rmb": "Repayment RMB Value",
        "payment_method": "Payment Method / Account",
        "payment_method_placeholder": "Cash / bank transfer / WeChat / Alipay",
        "settlement_reference": "Settlement Reference",
        "settlement_ref_placeholder": "Receipt / bank ref / note",
        "save_edited": "Save Edited Transaction",
        "save_credit_payment": "Save Credit Payment Details",
        "close": "Close",
        
        # ── Settlement Status ───────────────────────────────────────────────
        "payment_settled": "Payment settled",
        "credit_open": "Credit open",
        "part_payment": "Part payment noted",
        "credit_payment_details": "Credit payment details",
        "paid": "Paid",
        
        # ── Customer Card ───────────────────────────────────────────────────
        "total_received_usd": "Total Received USD",
        "total_received_rmb": "Total Received RMB Value",
        "total_paid_usd": "Total Paid USD Value",
        "total_paid_rmb": "Total Paid RMB",
        "net_balance_usd": "Net Balance USD",
        "net_balance_rmb": "Net Balance RMB",
        "last_record": "Last Record",
        "action": "Action",
        "balanced": "Balanced",
        "customer_owes": "Customer owes company",
        "we_owe_status": "We owe / holding customer money",
        
        # ─── Delete Modal ───────────────────────────────────────────────────
        "delete_password_title": "Enter Password to Delete All Data",
        "delete_password_placeholder": "Enter password",
        "wrong_password": "Wrong password. Access denied.",
        "confirm_delete_all": "Are you sure you want to delete ALL data? This cannot be undone.",
        "delete_all_btn": "Delete All",
        "cancel": "Cancel",
        "all_deleted": "All data has been deleted.",
        
        # ── Alerts ──────────────────────────────────────────────────────────
        "fill_required": "Enter customer, date, and amount.",
        "saved_success": "Saved. Dashboard updated.",
        "confirm_delete_record": "Delete this record?",
        "record_not_found": "Record not found.",
        "edited_success": "Transaction edited successfully.",
        "credit_not_found": "Credit record not found.",
        "credit_only": "This section is only for credit transactions.",
        "enter_amount_back": "Enter the amount the customer paid back.",
        "credit_saved": "Payment details saved inside the credit record.",
        "saving": "Saving...",
        
        # ── Table Headers ───────────────────────────────────────────────────
        "customer": "Customer",
        "paid_to_col": "Paid To",
    },
    
    "fr": {
        # ── Transfer Header ────────────────────────────────────────────────
        "transfer_header": "Système de Contrôle des Transferts Weltinai",
        "transfer_subheader": "USD reçu • RMB payé • conversion automatique • suppression protégée",
        
        # ── Top Cards ───────────────────────────────────────────────────────
        "total_customers": "Total Clients",
        "we_owe_holding": "Nous Devons / En Attente",
        "customers_owe_company": "Clients Doivent à l'Entreprise",
        "total_paid_suppliers": "Total Payé aux Fournisseurs",
        
        # ── Tabs ────────────────────────────────────────────────────────────
        "dashboard": "Tableau de Bord",
        "add_record": "Ajouter un Enregistrement",
        "customer_details": "Détails Complets du Client",
        "statement": "Relevé / PDF",
        "data_backup": "Données / Sauvegarde",
        
        # ── Dashboard ───────────────────────────────────────────────────────
        "advanced_dashboard": "Tableau de Bord Client Avancé",
        "rate_notice": "Le taux est optionnel. Si vous entrez du RMB sans taux, le système enregistre uniquement le montant en RMB. Si vous entrez un taux, il convertit également ce RMB en USD et met à jour le solde USD.",
        "search_customer": "Rechercher un client...",
        "optional_rate": "Taux d'affichage optionnel pour le solde RMB",
        "no_customer": "Aucun client pour l'instant. Cliquez sur Ajouter un Enregistrement et enregistrez une transaction.",
        
        # ── Add Record ──────────────────────────────────────────────────────
        "customer_name": "Nom du Client",
        "date": "Date",
        "currency_entering": "Devise Saisie",
        "transaction_type": "Type de Transaction",
        "type_received": "Argent Reçu du Client",
        "type_paid_balance": "Paiement Effectué Pour le Client Depuis le Solde",
        "type_paid_credit": "Paiement Effectué Pour le Client à Crédit",
        "type_refund": "Remboursement / Retourné au Client",
        "type_plus": "Correction Positive",
        "type_minus": "Correction Négative",
        "amount": "Montant",
        "rate_rmb": "Taux RMB par $1",
        "rate_placeholder": "Optionnel, exemple : 6.80",
        "usd_value": "Valeur USD",
        "rmb_value": "Valeur RMB",
        "usd_note": "Si aucun taux n'est entré pour le RMB, la valeur USD reste $0.00.",
        "rmb_note": "Les enregistrements RMB peuvent être sauvegardés sans taux, mais le solde USD nécessite un taux pour la conversion.",
        "rmb_payment_notice": "Pour les paiements RMB qui doivent réduire un solde USD, entrez le taux. Exemple : ¥21 235,50 à 6,77 = $3 136,71 déduits.",
        "paid_to": "Payé à / Fournisseur",
        "paid_to_placeholder": "Nom du fournisseur ou du destinataire",
        "reference": "Référence",
        "reference_placeholder": "SWIFT / PI / Numéro de facture",
        "notes": "Notes",
        "details_placeholder": "Détails",
        "save_record": "Enregistrer",
        "clear": "Effacer",
        
        # ── Recent Records ──────────────────────────────────────────────────
        "recent_records": "Enregistrements Récents",
        "entered": "Saisi",
        "rate": "Taux",
        "type": "Type",
        "edit": "Modifier",
        "delete": "Supprimer",
        
        # ── Customer Details ────────────────────────────────────────────────
        "type_customer_name": "Saisir le nom du client...",
        "no_customer_found": "Aucun client trouvé.",
        "balance_usd": "Solde USD",
        "balance_rmb": "Solde RMB",
        "total_received": "Total Reçu",
        "total_paid": "Total Payé",
        "full_details": "Détails Complets",
        
        # ── Statement ───────────────────────────────────────────────────────
        "customer_statement": "Relevé Client",
        "generate_statement": "Générer le Relevé",
        "print_pdf": "Imprimer / Enregistrer PDF",
        "statement_title": "Relevé",
        "running_usd": "USD Cumulé",
        "running_rmb": "RMB Cumulé",
        "currency": "Devise",
        "all": "TOUT",
        
        # ── Backup ──────────────────────────────────────────────────────────
        "backup_export": "Sauvegarde / Export",
        "export_csv": "Exporter Excel CSV",
        "download_backup": "Télécharger la Sauvegarde",
        "delete_all": "Supprimer Toutes les Données",
        "delete_notice": "La suppression nécessite maintenant un mot de passe. Vos enregistrements ne sont pas supprimés par cette mise à jour.",
        "import_backup": "Importer une Sauvegarde",
        "imported_success": "Sauvegarde importée.",
        "invalid_backup": "Fichier de sauvegarde invalide.",
        
        # ── Edit Modal ──────────────────────────────────────────────────────
        "edit_settle": "Modifier / Régler une Transaction à Crédit",
        "edit_description": "Utilisez ceci lorsqu'un paiement à crédit est remboursé par le client. Choisissez si le remboursement a été effectué en USD ou en RMB.",
        "optional": "Optionnel",
        "structured_credit": "Règlement de crédit structuré",
        "credit_description": "Cette section n'apparaît que pour les paiements à crédit. Utilisez-la pour enregistrer comment le crédit a été remboursé.",
        "customer_paid_back_currency": "Devise de Remboursement du Client",
        "customer_paid_back_amount": "Montant Remboursé par le Client",
        "amount_received": "Montant reçu",
        "repayment_usd": "Valeur USD du Remboursement",
        "repayment_rmb": "Valeur RMB du Remboursement",
        "payment_method": "Méthode de Paiement / Compte",
        "payment_method_placeholder": "Espèces / virement bancaire / WeChat / Alipay",
        "settlement_reference": "Référence de Règlement",
        "settlement_ref_placeholder": "Reçu / référence bancaire / note",
        "save_edited": "Enregistrer la Transaction Modifiée",
        "save_credit_payment": "Enregistrer les Détails du Paiement à Crédit",
        "close": "Fermer",
        
        # ── Settlement Status ───────────────────────────────────────────────
        "payment_settled": "Paiement réglé",
        "credit_open": "Crédit ouvert",
        "part_payment": "Paiement partiel noté",
        "credit_payment_details": "Détails du paiement à crédit",
        "paid": "Payé",
        
        # ── Customer Card ───────────────────────────────────────────────────
        "total_received_usd": "Total Reçu USD",
        "total_received_rmb": "Total Reçu Valeur RMB",
        "total_paid_usd": "Total Payé Valeur USD",
        "total_paid_rmb": "Total Payé RMB",
        "net_balance_usd": "Solde Net USD",
        "net_balance_rmb": "Solde Net RMB",
        "last_record": "Dernier Enregistrement",
        "action": "Action",
        "balanced": "Équilibré",
        "customer_owes": "Le client doit à l'entreprise",
        "we_owe_status": "Nous devons / Nous détenons l'argent du client",
        
        # ─── Delete Modal ───────────────────────────────────────────────────
        "delete_password_title": "Entrez le Mot de Passe pour Tout Supprimer",
        "delete_password_placeholder": "Entrez le mot de passe",
        "wrong_password": "Mot de passe incorrect. Accès refusé.",
        "confirm_delete_all": "Êtes-vous sûr de vouloir supprimer TOUTES les données ? Cette action est irréversible.",
        "delete_all_btn": "Tout Supprimer",
        "cancel": "Annuler",
        "all_deleted": "Toutes les données ont été supprimées.",
        
        # ── Alerts ──────────────────────────────────────────────────────────
        "fill_required": "Entrez le client, la date et le montant.",
        "saved_success": "Enregistré. Tableau de bord mis à jour.",
        "confirm_delete_record": "Supprimer cet enregistrement ?",
        "record_not_found": "Enregistrement introuvable.",
        "edited_success": "Transaction modifiée avec succès.",
        "credit_not_found": "Enregistrement de crédit introuvable.",
        "credit_only": "Cette section est réservée aux transactions à crédit.",
        "enter_amount_back": "Entrez le montant remboursé par le client.",
        "credit_saved": "Détails du paiement enregistrés dans l'enregistrement de crédit.",
        "saving": "Enregistrement...",
        
        # ── Table Headers ───────────────────────────────────────────────────
        "customer": "Client",
        "paid_to_col": "Payé À",
    },
}


def get_translations(lang: str) -> dict:
    """Return the translation dictionary for the given language code."""
    return TRANSLATIONS.get(lang, TRANSLATIONS["en"])