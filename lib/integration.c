#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define IP_SIZE 16
#define db "database.dat"

void add_server(const char *ip, int x, int y) {
	char buffer[IP_SIZE];
	strcpy(buffer, ip);

	if (strlen(buffer) < 7 || strlen(buffer) > 15) {
		return;
	}else {
		FILE *file = fopen(db, "a");
		if (file == NULL) {
			return;
		}
		fprintf(file, "SERVER: " "%s " "%d " "%d\n", buffer, x, y);
		fclose(file);
	}
}

void add_host(const char *ip, int x, int y) {
	char buffer[IP_SIZE];
	strcpy(buffer, ip);

	if (strlen(buffer) < 7 || strlen(buffer) > 15) {
		return;
	}else {
		FILE *file = fopen(db, "a");
		if (file == NULL) {
			return;
		}
		fprintf(file, "HOST: " "%s " "%d " "%d\n", buffer, x, y);
		fclose(file);
	}
}

void list_servers(const char *name) {
	FILE *file = fopen(db, "r");
	char linha[256];
	if (file == NULL) {
		return;
	}
	
	while(fgets(linha, sizeof(linha), file) != NULL) {
		if(strstr(linha, name) != NULL) {
			FILE *temp = fopen("tempf.txt", "a");
			if(temp == NULL) {
                fclose(file);
				return;
			}
			fprintf(temp, "%s", linha);
			fclose(temp);
		}
	}
	fclose(file);
}

void list_hosts(const char *name) {
	FILE *file = fopen(db, "r");
	char linha[256];
	if (file == NULL) {
		return;
	}
	
	while(fgets(linha, sizeof(linha), file) != NULL) {
		if(strstr(linha, name) != NULL) {
			FILE *temp = fopen("tempf.txt", "a");
			if(temp == NULL) {
                fclose(file);
				return;
			}
			fprintf(temp, "%s", linha);
			fclose(temp);
		}
	}
	fclose(file);
}
